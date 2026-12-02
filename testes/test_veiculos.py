
import unittest

from modelos.categorias import (
    CarroEconomico, CarroSedan, CarroSUV, CarroPicape, criar_veiculo
)
from modelos.validacoes import (
    validar_placa, tipo_placa, formatar_placa, mascara_placa
)


class TestPolimorfismo(unittest.TestCase):
    """Cada categoria tem sua própria regra em calcular_valor()."""

    def test_cada_categoria_calcula_o_proprio_valor(self):
        esperado = {
            CarroEconomico: 200.00,  # sem acréscimo
            CarroSedan: 210.00,      # +5%
            CarroSUV: 220.00,        # +10%
            CarroPicape: 230.00,     # +15%
        }

        for classe, valor in esperado.items():
            with self.subTest(categoria=classe.__name__):
                carro = classe("ABC1D23", "Modelo", 100)
                self.assertEqual(carro.calcular_valor(2), valor)

    def test_recusa_quantidade_de_dias_invalida(self):
        for classe in (CarroEconomico, CarroSedan, CarroSUV, CarroPicape):
            with self.subTest(categoria=classe.__name__):
                with self.assertRaises(ValueError):
                    classe("ABC1D23", "Modelo", 100).calcular_valor(0)


class TestHeranca(unittest.TestCase):

    def test_categorias_herdam_de_veiculo(self):
        from modelos.veiculo import Veiculo

        for classe in (CarroEconomico, CarroSedan, CarroSUV, CarroPicape):
            with self.subTest(categoria=classe.__name__):
                self.assertTrue(issubclass(classe, Veiculo))

    def test_criar_veiculo_escolhe_a_classe_certa(self):
        carro = criar_veiculo("Sedan", "ABC1D23", "Corolla", 180)

        self.assertIsInstance(carro, CarroSedan)
        self.assertEqual(carro.modelo, "Corolla")

    def test_criar_veiculo_recusa_categoria_desconhecida(self):
        with self.assertRaises(ValueError):
            criar_veiculo("Caminhão", "ABC1D23", "Modelo", 100)


class TestEncapsulamentoVeiculo(unittest.TestCase):

    def setUp(self):
        self.carro = CarroSedan("ABC1D23", "Corolla", 180)

    def test_comeca_disponivel(self):
        self.assertTrue(self.carro.disponivel)

    def test_alugar_deixa_indisponivel(self):
        self.assertTrue(self.carro.alugar())
        self.assertFalse(self.carro.disponivel)

    def test_nao_aluga_carro_ja_alugado(self):
        self.carro.alugar()
        self.assertFalse(self.carro.alugar())

    def test_devolver_deixa_disponivel(self):
        self.carro.alugar()
        self.carro.devolver()
        self.assertTrue(self.carro.disponivel)

    def test_disponivel_e_somente_leitura(self):
        with self.assertRaises(AttributeError):
            self.carro.disponivel = False


class TestPlaca(unittest.TestCase):

    def test_reconhece_placa_mercosul(self):
        self.assertEqual(tipo_placa("ABC1D23"), "Mercosul")

    def test_reconhece_placa_antiga(self):
        self.assertEqual(tipo_placa("ABC-1234"), "Antiga")
        self.assertEqual(tipo_placa("abc1234"), "Antiga")

    def test_validar_placa_normaliza(self):
        self.assertEqual(validar_placa("abc-1234"), "ABC1234")
        self.assertEqual(validar_placa("abc1d23"), "ABC1D23")

    def test_recusa_placa_invalida(self):
        for placa in ("AB12345", "ABCD123", "ABC12", ""):
            with self.subTest(placa=placa):
                with self.assertRaises(ValueError):
                    validar_placa(placa)

    def test_formata_placa_para_exibir(self):
        self.assertEqual(formatar_placa("ABC1234"), "ABC-1234")
        self.assertEqual(formatar_placa("ABC1D23"), "ABC1D23")

    def test_mascara_placa_enquanto_digita(self):
        self.assertEqual(mascara_placa("abc1"), "ABC1")
        self.assertEqual(mascara_placa("abc1234"), "ABC-1234")
        self.assertEqual(mascara_placa("abc1d23"), "ABC1D23")


if __name__ == "__main__":
    unittest.main()
