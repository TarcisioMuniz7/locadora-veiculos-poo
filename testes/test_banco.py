
import gc
import sqlite3
import tempfile
import unittest
from pathlib import Path

import banco.conexao as conexao
from banco.cliente_dao import ClienteDAO
from banco.locacao_dao import LocacaoDAO
from banco.usuario_dao import UsuarioDAO
from banco.veiculo_dao import VeiculoDAO
from modelos.categorias import criar_veiculo
from modelos.cliente import Cliente


class TestComBancoTemporario(unittest.TestCase):
    """Cada teste usa um banco novo e vazio. O banco real não é tocado."""

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.caminho_original = conexao.CAMINHO_BANCO

        conexao.CAMINHO_BANCO = Path(self.pasta.name) / "teste.db"
        conexao.criar_tabelas()

    def tearDown(self):
        conexao.CAMINHO_BANCO = self.caminho_original
        # Fecha conexões pendentes antes de apagar o arquivo (Windows).
        gc.collect()
        self.pasta.cleanup()

    def cadastrar_cliente(self, cpf="12345678909"):
        cliente = Cliente("Ana Souza", cpf, "71999998888")
        return ClienteDAO().cadastrar(cliente)

    def cadastrar_veiculo(self, categoria="Sedan", placa="ABC1D23"):
        veiculo = criar_veiculo(categoria, placa, "Corolla", 180)
        return VeiculoDAO().cadastrar(veiculo, categoria)


class TestUsuarioDAO(TestComBancoTemporario):

    def test_cria_admin_padrao(self):
        self.assertTrue(UsuarioDAO().autenticar("admin", "admin123"))

    def test_recusa_senha_errada(self):
        self.assertFalse(UsuarioDAO().autenticar("admin", "errada"))

    def test_recusa_usuario_inexistente(self):
        self.assertFalse(UsuarioDAO().autenticar("joao", "admin123"))

    def test_senha_nao_e_salva_em_texto_puro(self):
        with conexao.conectar() as banco:
            senha_salva = banco.execute(
                "SELECT senha_hash FROM usuarios WHERE usuario = 'admin'"
            ).fetchone()[0]

        self.assertNotEqual(senha_salva, "admin123")

    def test_nao_duplica_admin_ao_reabrir(self):
        conexao.criar_tabelas()

        with conexao.conectar() as banco:
            total = banco.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0]

        self.assertEqual(total, 1)


class TestClienteDAO(TestComBancoTemporario):

    def test_cadastra_e_lista(self):
        self.cadastrar_cliente()
        clientes = ClienteDAO().listar()

        self.assertEqual(len(clientes), 1)
        self.assertEqual(clientes[0][1], "Ana Souza")

    def test_recusa_cpf_duplicado(self):
        self.cadastrar_cliente()

        with self.assertRaises(sqlite3.IntegrityError):
            self.cadastrar_cliente()


class TestVeiculoDAO(TestComBancoTemporario):

    def test_cadastra_e_lista(self):
        self.cadastrar_veiculo()
        _id, placa, modelo, categoria, valor, disponivel = (
            VeiculoDAO().listar()[0]
        )

        self.assertEqual(placa, "ABC1D23")
        self.assertEqual(categoria, "Sedan")
        self.assertEqual(disponivel, 1)

    def test_recusa_placa_duplicada(self):
        self.cadastrar_veiculo()

        with self.assertRaises(sqlite3.IntegrityError):
            self.cadastrar_veiculo()


class TestLocacaoDAO(TestComBancoTemporario):

    def setUp(self):
        super().setUp()
        self.dao = LocacaoDAO()
        self.cliente_id = self.cadastrar_cliente()
        self.veiculo_id = self.cadastrar_veiculo("Sedan")

    def test_registra_com_valor_da_categoria(self):
        _locacao_id, valor = self.dao.registrar_locacao(
            self.cliente_id, self.veiculo_id, 3
        )

        self.assertEqual(valor, 567.00)  # 180 x 3 x 1,05

    def test_veiculo_alugado_some_dos_disponiveis(self):
        self.dao.registrar_locacao(self.cliente_id, self.veiculo_id, 3)

        self.assertEqual(self.dao.listar_veiculos_disponiveis(), [])

    def test_nao_aluga_veiculo_ja_alugado(self):
        self.dao.registrar_locacao(self.cliente_id, self.veiculo_id, 3)

        with self.assertRaises(ValueError):
            self.dao.registrar_locacao(self.cliente_id, self.veiculo_id, 2)

    def test_recusa_cliente_inexistente(self):
        with self.assertRaises(ValueError):
            self.dao.registrar_locacao(999, self.veiculo_id, 3)

    def test_finalizar_libera_o_veiculo(self):
        locacao_id, _valor = self.dao.registrar_locacao(
            self.cliente_id, self.veiculo_id, 3
        )
        self.dao.finalizar_locacao(locacao_id)

        self.assertEqual(len(self.dao.listar_veiculos_disponiveis()), 1)
        self.assertEqual(self.dao.listar_locacoes()[0][-1], "Finalizada")

    def test_nao_finaliza_duas_vezes(self):
        locacao_id, _valor = self.dao.registrar_locacao(
            self.cliente_id, self.veiculo_id, 3
        )
        self.dao.finalizar_locacao(locacao_id)

        with self.assertRaises(ValueError):
            self.dao.finalizar_locacao(locacao_id)


if __name__ == "__main__":
    unittest.main()
