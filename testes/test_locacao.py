
import unittest

from modelos.categorias import CarroEconomico, CarroSUV
from modelos.cliente import Cliente
from modelos.locacao import Locacao


class TestLocacao(unittest.TestCase):
    """A Locacao é composta por um Cliente e um Veiculo."""

    def setUp(self):
        self.cliente = Cliente("João Silva", "12345678909", "71999999999")
        self.veiculo = CarroEconomico("ABC1234", "Fiat Mobi", 100)

    def test_registra_locacao_e_calcula_valor(self):
        locacao = Locacao(self.cliente, self.veiculo, 3)

        self.assertEqual(locacao.valor_total, 300)
        self.assertEqual(locacao.status, "Ativa")
        self.assertIs(locacao.cliente, self.cliente)
        self.assertIs(locacao.veiculo, self.veiculo)

    def test_usa_a_regra_da_categoria_do_veiculo(self):
        suv = CarroSUV("XYZ5K78", "Jeep Compass", 200)
        locacao = Locacao(self.cliente, suv, 3)

        self.assertEqual(locacao.valor_total, 660)

    def test_veiculo_fica_indisponivel(self):
        Locacao(self.cliente, self.veiculo, 3)
        self.assertFalse(self.veiculo.disponivel)

    def test_nao_aluga_veiculo_indisponivel(self):
        Locacao(self.cliente, self.veiculo, 3)

        with self.assertRaises(ValueError):
            Locacao(self.cliente, self.veiculo, 2)

    def test_recusa_dias_invalidos(self):
        with self.assertRaises(ValueError):
            Locacao(self.cliente, self.veiculo, 0)

        self.assertTrue(self.veiculo.disponivel)

    def test_finalizar_devolve_o_veiculo(self):
        locacao = Locacao(self.cliente, self.veiculo, 3)

        self.assertTrue(locacao.finalizar())
        self.assertEqual(locacao.status, "Finalizada")
        self.assertTrue(self.veiculo.disponivel)

    def test_nao_finaliza_duas_vezes(self):
        locacao = Locacao(self.cliente, self.veiculo, 3)
        locacao.finalizar()

        self.assertFalse(locacao.finalizar())


if __name__ == "__main__":
    unittest.main()
