
import unittest

from modelos.cliente import Cliente
from modelos.validacoes import mascara_cpf, mascara_telefone

CPF_VALIDO = "123.456.789-09"
CELULAR_VALIDO = "(71) 99999-8888"


class TestCliente(unittest.TestCase):

    def test_cria_cliente_valido(self):
        cliente = Cliente("Ana Souza", CPF_VALIDO, CELULAR_VALIDO)

        self.assertEqual(cliente.nome, "Ana Souza")
        self.assertEqual(cliente.cpf, "12345678909")
        self.assertEqual(cliente.telefone, "71999998888")

    def test_aceita_telefone_fixo(self):
        cliente = Cliente("Ana Souza", CPF_VALIDO, "(71) 3333-4444")
        self.assertEqual(cliente.telefone, "7133334444")

    def test_exibir_dados_formata_cpf_e_telefone(self):
        cliente = Cliente("Ana Souza", "12345678909", "71999998888")
        texto = cliente.exibir_dados()

        self.assertIn("CPF: 123.456.789-09", texto)
        self.assertIn("Telefone: (71) 99999-8888", texto)


class TestEncapsulamentoCliente(unittest.TestCase):

    def test_cpf_e_somente_leitura(self):
        cliente = Cliente("Ana Souza", CPF_VALIDO, CELULAR_VALIDO)

        with self.assertRaises(AttributeError):
            cliente.cpf = "98765432100"

    def test_atributo_privado_nao_e_acessivel_de_fora(self):
        cliente = Cliente("Ana Souza", CPF_VALIDO, CELULAR_VALIDO)

        with self.assertRaises(AttributeError):
            cliente.__cpf


class TestValidacaoCliente(unittest.TestCase):

    def test_recusa_cpf_com_digito_verificador_errado(self):
        with self.assertRaises(ValueError):
            Cliente("Ana Souza", "123.456.789-00", CELULAR_VALIDO)

    def test_recusa_cpf_com_digitos_repetidos(self):
        with self.assertRaises(ValueError):
            Cliente("Ana Souza", "111.111.111-11", CELULAR_VALIDO)

    def test_recusa_cpf_incompleto(self):
        with self.assertRaises(ValueError):
            Cliente("Ana Souza", "123.456", CELULAR_VALIDO)

    def test_recusa_telefone_sem_ddd(self):
        with self.assertRaises(ValueError):
            Cliente("Ana Souza", CPF_VALIDO, "99999-8888")

    def test_recusa_celular_sem_nove(self):
        with self.assertRaises(ValueError):
            Cliente("Ana Souza", CPF_VALIDO, "(71) 89999-8888")

    def test_recusa_nome_muito_curto(self):
        with self.assertRaises(ValueError):
            Cliente("Al", CPF_VALIDO, CELULAR_VALIDO)


class TestMascaras(unittest.TestCase):

    def test_mascara_cpf_enquanto_digita(self):
        self.assertEqual(mascara_cpf("123"), "123")
        self.assertEqual(mascara_cpf("1234567"), "123.456.7")
        self.assertEqual(mascara_cpf("12345678909"), "123.456.789-09")

    def test_mascara_cpf_ignora_digitos_extras(self):
        self.assertEqual(mascara_cpf("1234567890999"), "123.456.789-09")

    def test_mascara_telefone_fixo_e_celular(self):
        self.assertEqual(mascara_telefone("7133334444"), "(71) 3333-4444")
        self.assertEqual(mascara_telefone("71999998888"), "(71) 99999-8888")


if __name__ == "__main__":
    unittest.main()
