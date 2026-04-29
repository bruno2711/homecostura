import { useEffect, useState } from 'react';
import axios from 'axios';

const API_URL = 'http://127.0.0.1:8000';

function App() {
  // --- ESTADOS DE NAVEGAÇÃO E DADOS ---
  const [abaAtiva, setAbaAtiva] = useState('home');
  const [pedidos, setPedidos] = useState([]);
  const [produtos, setProdutos] = useState([]);

  // --- ESTADOS DO FORMULÁRIO DE PEDIDOS ---
  const [formPedido, setFormPedido] = useState({ cliente: '', peca: '', servicoId: '', quantidade: 1 });

  // --- ESTADOS DO FORMULÁRIO DE PRODUTOS (Cadastro e Edição) ---
  const [formProduto, setFormProduto] = useState({ id: null, servico: '', preco: '' });

  // --- FUNÇÕES DE CARREGAMENTO (GET) ---
  const carregarDados = async () => {
    try {
      const [resProdutos, resPedidos] = await Promise.all([
        axios.get(`${API_URL}/produto/`),
        axios.get(`${API_URL}/pedidos`)
      ]);
      setProdutos(resProdutos.data);
      setPedidos(resPedidos.data);
    } catch (error) {
      console.error("Erro ao carregar dados:", error);
    }
  };

  useEffect(() => { carregarDados(); }, []);

  // --- LÓGICA DE PRODUTOS (POST/PUT) ---
  const salvarProduto = async (e) => {
    e.preventDefault();
    const payload = { servico: formProduto.servico, preco: parseFloat(formProduto.preco) };
    
    try {
      if (formProduto.id) {
        await axios.put(`${API_URL}/editar_produto/${formProduto.id}`, payload);
      } else {
        await axios.post(`${API_URL}/registrar_produto`, payload);
      }
      alert("Sucesso!");
      setFormProduto({ id: null, servico: '', preco: '' }); // Limpa form
      carregarDados();
    } catch (error) { console.error("Erro ao salvar produto:", error); }
  };

  const selecionarParaEditar = (id) => {
    const p = produtos.find(prod => prod.id === parseInt(id));
    if (p) setFormProduto({ id: p.id, servico: p.servico, preco: p.preco });
  };

  // --- LÓGICA DE PEDIDOS (POST) ---
  const cadastrarPedido = async (e) => {
    e.preventDefault();
    try {
      await axios.post(`${API_URL}/registrar_servico`, {
        ...formPedido,
        servico_id: parseInt(formPedido.servicoId),
        quantidade: parseInt(formPedido.quantidade)
      });
      alert("Pedido cadastrado!");
      setFormPedido({ cliente: '', peca: '', servicoId: '', quantidade: 1 });
      carregarDados();
    } catch (error) { console.error("Erro ao cadastrar pedido:", error); }
  };

  // --- UTILITÁRIOS ---
  const formatarMoeda = (v) => new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' }).format(v || 0);

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif', maxWidth: '900px', margin: '0 auto' }}>
      <nav style={{ marginBottom: '20px', display: 'flex', gap: '10px' }}>
        {['home', 'pedidos', 'produtos'].map(aba => (
          <button key={aba} onClick={() => setAbaAtiva(aba)} style={{ padding: '10px', textTransform: 'capitalize' }}>
            {aba}
          </button>
        ))}
      </nav>

      {abaAtiva === 'home' && (
        <div style={{ textAlign: 'center' }}>
          <h1>🧵 Sistema Costura Pro</h1>
          <p>Gerencie seus produtos e pedidos de forma simplificada.</p>
        </div>
      )}

      {abaAtiva === 'pedidos' && (
        <>
          <section style={{ background: '#1a1a1a', padding: '15px', borderRadius: '8px' }}>
            <h2>Novo Pedido</h2>
            <form onSubmit={cadastrarPedido} style={{ display: 'grid', gap: '10px' }}>
              <input placeholder="Cliente" value={formPedido.cliente} onChange={e => setFormPedido({...formPedido, cliente: e.target.value})} />
              <input placeholder="Peça (Ex: Calça Jeans)" value={formPedido.peca} onChange={e => setFormPedido({...formPedido, peca: e.target.value})} />
              <select value={formPedido.servicoId} onChange={e => setFormPedido({...formPedido, servicoId: e.target.value})}>
                <option value="">Selecione o serviço</option>
                {produtos.map(p => <option key={p.id} value={p.id}>{p.servico} ({formatarMoeda(p.preco)})</option>)}
              </select>
              <input type="number" value={formPedido.quantidade} onChange={e => setFormPedido({...formPedido, quantidade: e.target.value})} />
              <button type="submit" style={{ background: '#28a745', color: '#fff', border: 'none', padding: '10px' }}>Registrar Serviço</button>
            </form>
          </section>

          <h2>Lista de Serviços</h2>
          <table border="1" cellPadding="10" style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead>
              <tr style={{ background: '#eee' }}>
                <th>Cliente</th><th>Peça</th><th>Serviço</th><th>Qtd</th><th>Total</th>
              </tr>
            </thead>
            <tbody>
              {pedidos.map((p, i) => (
                <tr key={i}>
                  <td>{p.cliente}</td><td>{p.peca}</td><td>{p.servico}</td><td>{p.quantidade}</td><td>{formatarMoeda(p.valortotal)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </>
      )}

      {abaAtiva === 'produtos' && (
        <>
          <section style={{ background: '#1a1a1a', padding: '15px', borderRadius: '8px', marginBottom: '20px' }}>
            <h2>{formProduto.id ? "Editar Produto" : "Novo Produto"}</h2>
            <div style={{ display: 'flex', gap: '10px', marginBottom: '10px' }}>
                <small>Para editar, escolha no select:</small>
                <select value={formProduto.id || ''} onChange={e => selecionarParaEditar(e.target.value)}>
                    <option value="">--- Novo Cadastro ---</option>
                    {produtos.map(p => <option key={p.id} value={p.id}>{p.servico}</option>)}
                </select>
            </div>
            <form onSubmit={salvarProduto} style={{ display: 'flex', gap: '10px' }}>
              <input placeholder="Nome do Serviço" value={formProduto.servico} onChange={e => setFormProduto({...formProduto, servico: e.target.value})} />
              <input type="number" placeholder="Preço" value={formProduto.preco} onChange={e => setFormProduto({...formProduto, preco: e.target.value})} />
              <button type="submit">{formProduto.id ? "Atualizar" : "Cadastrar"}</button>
              {formProduto.id && <button type="button" onClick={() => setFormProduto({id: null, servico: '', preco: ''})}>Cancelar</button>}
            </form>
          </section>

          <h2>Tabela de Preços</h2>
          <table border="1" cellPadding="10" style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead>
              <tr style={{ background: '#eee' }}><th>Serviço</th><th>Preço</th></tr>
            </thead>
            <tbody>
              {produtos.map(p => <tr key={p.id}><td>{p.servico}</td><td>{formatarMoeda(p.preco)}</td></tr>)}
            </tbody>
          </table>
        </>
      )}
    </div>
  );
}

export default App;