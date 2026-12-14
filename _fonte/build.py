# -*- coding: utf-8 -*-
# Gera index.html da apresentação LENTZ. Rodar: python _fonte/build.py
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ICONS = {
 'truck':'<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
 'trophy':'<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
 'fuel':'<line x1="3" x2="15" y1="22" y2="22"/><line x1="4" x2="14" y1="9" y2="9"/><path d="M14 22V4a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v18"/><path d="M14 13h2a2 2 0 0 1 2 2v2a2 2 0 0 0 2 2a2 2 0 0 0 2-2V9.83a2 2 0 0 0-.59-1.42L18 5"/>',
 'route':'<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
 'camera':'<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/>',
 'phone':'<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/>',
 'check':'<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
 'clip':'<rect width="8" height="4" x="8" y="2" rx="1" ry="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="m9 14 2 2 4-4"/>',
 'wrench':'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
 'users':'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'wallet':'<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
 'file':'<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/>',
 'chart':'<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
 'bot':'<path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/>',
 'shield':'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'bank':'<line x1="3" x2="21" y1="22" y2="22"/><line x1="6" x2="6" y1="18" y2="11"/><line x1="10" x2="10" y1="18" y2="11"/><line x1="14" x2="14" y1="18" y2="11"/><line x1="18" x2="18" y1="18" y2="11"/><polygon points="12 2 20 7 4 7"/>',
 'clock':'<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
 'dash':'<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/>',
 'lock':'<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 'chat':'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'calc':'<rect width="16" height="20" x="4" y="2" rx="2"/><line x1="8" x2="16" y1="6" y2="6"/><path d="M16 10h.01M12 10h.01M8 10h.01M12 14h.01M8 14h.01M12 18h.01M8 18h.01M16 14v4"/>',
 'target':'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 'gear':'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>',
 'cap':'<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 'search':'<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'trend':'<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
 'download':'<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
 'alert':'<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
 'layers':'<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
 'refresh':'<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
 'link':'<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>',
}
def ic(n):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'

WA = "https://wa.me/5551997721001?text=Ol%C3%A1!%20Quero%20agendar%20uma%20demonstra%C3%A7%C3%A3o%20do%20LENTZ%20Gest%C3%A3o%20de%20Transporte."

MODULES = [
 dict(id='modulos', vid='01-visao-geral', kicker='visão geral', title='Visão completa do mês',
  sub='Faturamento, diesel, resultado e alertas assim que você entra, em tempo real.',
  tags=['Indicadores em tempo real','Filtro por período e caminhão','Busca rápida em qualquer tela'],
  ben=[('truck','Quem está rodando agora, para onde e desde quando'),('trophy','Os motoristas que mais economizam diesel'),('lock','Cada usuário vê só o que a função dele permite')]),
 dict(id='operacao', vid='02-operacao', kicker='operação', title='Cada viagem, do início ao saldo',
  sub='Viagens, abastecimentos, manutenção e estoque ligados, da viagem aberta ao estoque da oficina.',
  tags=['Km em três marcos','Validação antes do caixa','Manutenção e estoque'],
  ben=[('route','Todas as viagens e a situação de cada uma'),('clip','O escritório confere cada despesa antes de pagar a comissão'),('wrench','Abastecimento vira conta a pagar sozinho e o estoque calcula o custo médio')]),
 dict(id='app-motorista', vid='03-app-do-motorista', kicker='app do motorista', title='App do motorista',
  sub='Para Android e iPhone. O motorista lança da estrada: km com foto do painel e despesa com foto do cupom.',
  tags=['Km com foto do painel','Despesa por foto','Funciona sem sinal'],
  ben=[('phone','Simples para quem está na boleia, com acesso próprio de cada motorista'),('camera','Comprovante não se perde mais: leitura automática do cupom'),('wrench','Pedido de manutenção e troca de óleo saem direto do caminhão')]),
 dict(id='motoristas', vid='04-motoristas', kicker='motoristas', title='Fechamento do motorista em um clique',
  sub='Comissão, folha e adiantamentos calculados sozinhos, com recibo pronto para imprimir.',
  tags=['Adiantamentos e vales','Extras ligados à viagem','Jornada pelo rastreador'],
  ben=[('clock','O que levava dias passa a levar minutos'),('wallet','Adiantamentos descontados sozinhos no fechamento do mês'),('file','Ficha completa: CNH, MOPP, ASO, toxicológico e histórico')]),
 dict(id='frota', vid='05-frota', kicker='frota', title='Cada caminhão é uma unidade de negócio',
  sub='Custo por km, consumo e resultado de cada placa, com metas que você define.',
  tags=['Custo por km','Resultado por placa','Metas gerenciais'],
  ben=[('trend','Saiba qual caminhão dá lucro e qual está dando prejuízo'),('route','Km rodado vazio custa caro: veja quanto cada placa roda sem carga'),('target','Pneus e manutenção controlados um a um, numa ficha só por placa')]),
 dict(id='financeiro', vid='06-financeiro', kicker='financeiro', title='Financeiro e DRE automáticos',
  sub='Contas a pagar, notas, conciliação bancária e DRE por competência, montados a partir dos lançamentos.',
  tags=['Contas e faturas','Conciliação bancária','DRE por competência'],
  ben=[('wallet','Uma lista única do que a empresa deve'),('bank','Cada linha do banco com sugestão de conciliação pronta'),('lock','Mês fechado não muda: reabrir exige motivo e fica na auditoria')]),
 dict(id='relatorios', vid='07-relatorios', kicker='relatórios', title='37 relatórios prontos',
  sub='Financeiro, operacional, frota, gerencial e cadastros, em Excel ou PDF.',
  tags=['Excel e PDF','Ranking de clientes','Consumo por caminhão'],
  ben=[('download','Excel ou PDF em um clique'),('users','Ranking de clientes: quem deixa mais dinheiro na empresa'),('chart','DRE mês a mês e gastos de manutenção por caminhão')]),
 dict(id='ia', vid='08-inteligencia-artificial', kicker='inteligência artificial', title='Inteligência artificial que lê, lança e responde',
  sub='Um assistente que conhece os números da sua empresa e lê boleto, nota ou recibo para você.',
  tags=['Pergunte em português','Leitura de boleto, nota e recibo','Alerta quando a média cai'],
  ben=[('chat','Respostas em segundos, sem montar relatório'),('check','Nada é salvo sem você conferir'),('alert','Alerta quando a média cai, antes de virar prejuízo')]),
 dict(id='seguranca', vid='09-cadastros-e-seguranca', kicker='cadastros e segurança', title='Tudo registrado, nada se perde',
  sub='Cadastros, perfis de acesso, plano de contas e uma auditoria que ninguém apaga.',
  tags=['Perfis por função','Sascar e Focus NFe','Auditoria imutável'],
  ben=[('users','Caminhões, motoristas, fornecedores e usuários: nada se apaga, só se inativa'),('link','Integrado à Sascar e à Focus NFe: posições e notas fiscais entram sozinhas'),('shield','Quem criou, alterou ou excluiu fica registrado, nem o administrador apaga')]),
]

def module(m, i):
    rev = ' module--rev' if i % 2 else ''
    tone = 'darker' if i % 2 else 'dark'
    wm = '<img class="wm wm--left" src="assets/simbolo-lentz.svg" alt="" aria-hidden="true">' if i in (0, 4, 8) else ''
    lazy = '' if i == 0 else ' loading="lazy"'
    pills = ''.join(f'<li>{t}</li>' for t in m['tags'])
    ben = ''.join(f'<li class="reveal">{ic(k)}<span>{t}</span></li>' for k, t in m['ben'])
    return f'''
<!-- ============ MÓDULO · {m['kicker'].upper()} ============ -->
<section class="slide module module--{tone}{rev}" id="{m['id']}" data-title="{m['title']}">
  {wm}
  <div class="inner module__grid">
    <div class="module__text">
      <p class="script module__kicker reveal">{m['kicker']}</p>
      <h2 class="module__title reveal">{m['title']}</h2>
      <p class="module__sub reveal">{m['sub']}</p>
      <ul class="pills reveal">{pills}</ul>
      <ul class="benefits">{ben}</ul>
    </div>
    <figure class="module__shot reveal">
      <div class="mock">
        <div class="mock__bar"><i></i><i></i><i></i><span>LENTZ · Gestão de Transporte</span></div>
        <div class="mock__screen">
          <video muted loop playsinline preload="none" poster="assets/poster/{m['vid']}.jpg" data-src="assets/video/{m['vid']}.mp4" aria-label="Gravação ilustrativa: {m['title']}"></video>
          <img class="print-poster" src="assets/poster/{m['vid']}.jpg" alt="Tela ilustrativa: {m['title']}"{lazy}>
        </div>
      </div>
      <figcaption class="caption">Telas ilustrativas · Dados fictícios</figcaption>
    </figure>
  </div>
</section>
'''

modules_html = ''
for i, m in enumerate(MODULES):
    modules_html += module(m, i)
    if m['id'] == 'financeiro':
        modules_html += '''
<!-- ============ DRE · ESTRUTURA ============ -->
<section class="slide extra extra--dre module--dark" id="dre" data-title="DRE no padrão transportadora">
  <div class="inner extra__grid">
    <div class="extra__text">
      <p class="script module__kicker reveal">dre e resultado do mês</p>
      <h2 class="module__title reveal">O resultado real da empresa, sem esperar o contador</h2>
      <p class="module__sub reveal">Demonstrativo no padrão de transportadora, mês a mês e acumulado no ano, montado sozinho a partir dos lançamentos. Clique em qualquer número e veja de onde ele veio.</p>
      <ul class="pills reveal"><li>Margem de contribuição</li><li>EBITDA</li><li>Resultado líquido</li></ul>
    </div>
    <div class="dre reveal" role="table" aria-label="Estrutura do DRE com valores ocultos">
      <div class="dre__head" role="row"><span>Conta</span><span>Mês</span><span>Acumulado no ano</span></div>
      <div class="dre__row" role="row"><span>Receita bruta de fretes</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--sub" role="row"><span>(−) Impostos</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--tot" role="row"><span>= Receita líquida</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--sub" role="row"><span>(−) Custos variáveis: diesel, pedágio, comissão</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--tot" role="row"><span>= Margem de contribuição</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--sub" role="row"><span>(−) Despesas fixas e administrativas</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--tot" role="row"><span>= EBITDA</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--sub" role="row"><span>(−) Depreciação e financeiro</span><b>R$ ••••</b><b>R$ ••••</b></div>
      <div class="dre__row dre__row--end" role="row"><span>= Resultado líquido</span><b>R$ ••••</b><b>R$ ••••</b></div>
    </div>
  </div>
</section>
'''
    if m['id'] == 'ia':
        modules_html += f'''
<!-- ============ IA · DETALHE ============ -->
<section class="slide extra extra--ia module--darker" id="ia-detalhe" data-title="IA: leitura de comprovantes e assistente">
  <img class="wm wm--right" src="assets/simbolo-lentz.svg" alt="" aria-hidden="true">
  <div class="inner">
    <header class="extra__head">
      <p class="script module__kicker reveal">na prática</p>
      <h2 class="module__title reveal">A IA prepara. Você confere.</h2>
    </header>
    <div class="ia__grid">
      <div class="ia__card reveal">
        <h3>Leitura automática de comprovantes</h3>
        <ol class="ia__steps">
          <li>{ic('camera')}<div><b>Foto ou arquivo</b><span>O comprovante chega pelo app ou pelo escritório.</span></div></li>
          <li>{ic('bot')}<div><b>A IA extrai os dados</b><span>Tipo, fornecedor, data, litros, valor e placa.</span></div></li>
          <li>{ic('link')}<div><b>Lançamento criado</b><span>Vinculado à viagem e ao caminhão certos.</span></div></li>
          <li>{ic('check')}<div><b>Conferência humana com um clique</b><span>Nada vai para o financeiro sem conferência.</span></div></li>
        </ol>
      </div>
      <div class="ia__card ia__card--chat reveal">
        <h3>Assistente: pergunte ao sistema</h3>
        <p class="ia__lead">Responde em português, com os números da sua própria empresa.</p>
        <ul class="ia__chips">
          <li>“Resumo do mês”</li>
          <li>“Caminhões com custo por km acima da meta”</li>
          <li>“Quais lançamentos estão sem placa?”</li>
          <li>“Quanto a frota gastou de diesel este mês?”</li>
        </ul>
        <div class="chat" id="chat" aria-live="off">
          <div class="chat__log" id="chatLog"></div>
          <div class="chat__input"><span id="chatTyped">Resumo do mês</span><i class="chat__caret"></i></div>
        </div>
      </div>
    </div>
  </div>
</section>
'''

STEPS = [('phone','Motorista lança no app','Km e despesa pela foto, direto da estrada.'),
         ('bot','IA lê o comprovante','Tipo, fornecedor, data, litros, valor e placa.'),
         ('check','Escritório confere com um clique','Nada entra no financeiro sem conferência.'),
         ('refresh','Viagem, diesel e custos se atualizam','Tudo ligado à viagem e ao caminhão certos.'),
         ('chart','Resultado por caminhão e DRE prontos','Custo e margem de cada placa, sem esperar o contador.')]
flow = ''.join(f'<li class="flow__step reveal">{"<span class=flow__ic>"+ic(k)+"</span>"}<b>{t}</b><span>{d}</span></li>' for k, t, d in STEPS)

PROBLEMS = [('file','Informação espalhada','Planilhas, cadernos, comprovantes em papel e mensagens de WhatsApp que ninguém junta.'),
            ('calc','Custo real desconhecido','Frete fechado sem saber quanto custa cada quilômetro de cada caminhão.'),
            ('clock','Fechamento que leva dias','Comissão, adiantamentos e despesas do motorista conferidos na mão, todo mês.'),
            ('target','Decisão no instinto','Comprar caminhão, trocar rota, reajustar frete, tudo sem número confiável na mão.')]
prob = ''.join(f'<li class="card reveal"><span class="card__ic">{ic(k)}</span><h3>{t}</h3><p>{d}</p></li>' for k, t, d in PROBLEMS)

WHY = [('fuel','Diesel','É o maior custo da operação. Média por ciclo e ranking por motorista mostram onde está o desperdício.'),
       ('route','Preço do frete','Com o custo por km de cada placa, você para de fechar frete que dá prejuízo.'),
       ('clock','Tempo do escritório','Lançamento pela foto, IA e fechamento automático tiram horas de digitação e conferência todo mês.'),
       ('chart','Decisão','DRE e resultado por caminhão prontos, sem esperar o contador.')]
why = ''.join(f'<li class="card card--lg reveal"><span class="card__ic">{ic(k)}</span><h3>{t}</h3><p>{d}</p></li>' for k, t, d in WHY)

VS = [('“Acho que esse caminhão dá lucro”','Custo e margem de cada placa na tela'),
      ('Comprovantes em papel e no WhatsApp','Despesa lançada pela foto, direto da estrada'),
      ('Média de diesel calculada na mão','Média por ciclo, com alerta abaixo da meta'),
      ('Fechamento do motorista que leva dias','Fechamento calculado e aprovado em etapas'),
      ('Resultado só quando o contador manda','DRE do mês pronto, sempre atualizado')]
vs = ''.join(f'<li class="vs__row reveal"><span class="vs__no">{a}</span><span class="vs__arrow" aria-hidden="true">→</span><span class="vs__yes">{b}</span></li>' for a, b in VS)

IMPL = [('search','Diagnóstico','Entendemos sua operação, sua frota e como a empresa controla tudo hoje.'),
        ('gear','Configuração','Cadastramos caminhões, motoristas, metas e os dados que você já tem.'),
        ('cap','Treinamento','Equipe do escritório e motoristas prontos para usar no dia a dia.'),
        ('eye','Acompanhamento','Lemos juntos os primeiros resultados e ajustamos até a gestão rodar.')]
ICONS['eye'] = '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>'
impl = ''.join(f'<li class="tl__step reveal"><span class="tl__ic">{ic(k)}</span><h3>{t}</h3><p>{d}</p></li>' for k, t, d in IMPL)

FAQ = [('Meu motorista vai conseguir usar?','Sim. O app foi feito para quem está na boleia: poucos campos e despesa lançada por foto.'),
       ('Preciso abandonar minhas planilhas de uma vez?','Não. Na implantação, cadastramos os dados que você já tem.'),
       ('Quem faz a implantação?','A própria Lentz. A implantação do sistema e a consultoria são conosco, do diagnóstico ao acompanhamento.'),
       ('A IA lança sozinha?','Ela lê e prepara o lançamento, mas nada entra no financeiro sem conferência humana.'),
       ('Consigo exportar relatórios?','Sim, em Excel e PDF.'),
       ('Quanto tempo leva para implantar?','<span class="ph">[CONFIRMAR COM A LENTZ]</span>')]
faq = ''.join(f'<details class="faq__item reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)

PAGE = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LENTZ Gestão de Transporte | Apresentação</title>
<meta name="description" content="Sua frota sob controle, da viagem ao resultado.">
<meta property="og:type" content="website">
<meta property="og:title" content="LENTZ Gestão de Transporte | Apresentação">
<meta property="og:description" content="Sua frota sob controle, da viagem ao resultado.">
<meta property="og:image" content="assets/og.png">
<meta name="theme-color" content="#0A0908">
<link rel="icon" type="image/svg+xml" href="assets/simbolo-lentz.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Inter:wght@300;400;500&family=Jost:wght@200;300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>

<div class="progress" aria-hidden="true"><span id="progress"></span></div>

<header class="nav" id="nav">
  <a class="nav__brand" href="#capa" aria-label="LENTZ, início">
    <img src="assets/simbolo-lentz.svg" alt="" width="26" height="30">
    <img src="assets/wordmark-lentz.svg" alt="LENTZ" height="16" class="nav__word">
  </a>
  <nav class="nav__links" aria-label="Seções">
    <a href="#como-funciona">Como funciona</a>
    <a href="#modulos">Módulos</a>
    <a href="#vale-a-pena">Por que vale a pena</a>
    <a href="#implantacao">Implantação</a>
  </nav>
  <a class="btn btn--sm" href="#contato">Agendar demonstração</a>
</header>

<main>

<!-- ============ CAPA ============ -->
<section class="slide cover" id="capa" data-title="Capa">
  <img class="wm wm--cover" src="assets/simbolo-lentz.svg" alt="" aria-hidden="true">
  <div class="cover__inner reveal">
    <img class="cover__logo" src="assets/logo-lentz-offwhite.svg" alt="LENTZ" width="451" height="350">
    <p class="tag-caps cover__desc">Gestão de Transporte</p>
    <span class="hair" aria-hidden="true"></span>
    <p class="script cover__script">apresentação comercial</p>
    <h1 class="cover__title">Sua frota sob controle, <span>da viagem ao resultado.</span></h1>
    <p class="cover__sub">A plataforma de gestão feita para transportadoras rodoviárias de carga.</p>
    <p class="cover__scope">Sistema, implantação e consultoria: tudo com a Lentz</p>
    <div class="cover__cta">
      <a class="btn" href="#contato">Agende uma demonstração</a>
      <a class="link" href="#como-funciona">Ver como funciona <span aria-hidden="true">→</span></a>
    </div>
  </div>
  <div class="cover__scroll" aria-hidden="true"><span></span></div>
</section>

<!-- ============ O DESAFIO ============ -->
<section class="slide light" id="desafio" data-title="O desafio">
  <div class="inner">
    <p class="script module__kicker reveal">o desafio</p>
    <h2 class="light__title reveal">Sua transportadora fatura. Mas você sabe quanto realmente sobra?</h2>
    <ul class="cards cards--4">{prob}</ul>
  </div>
</section>

<!-- ============ APRESENTANDO ============ -->
<section class="slide intro module--dark" id="apresentando" data-title="Apresentando a LENTZ">
  <img class="wm wm--right" src="assets/simbolo-lentz.svg" alt="" aria-hidden="true">
  <div class="inner">
    <div class="intro__top">
      <h2 class="module__title intro__title reveal">A gestão completa da transportadora, numa plataforma só.</h2>
      <p class="intro__text reveal">A LENTZ nasceu dentro do transporte. Somos uma consultoria especializada em transportadoras e, depois de mais de três anos de desenvolvimento, criamos o sistema que sentíamos falta: um que transforma cada viagem em resultado.</p>
    </div>
    <ul class="pillars">
      <li class="reveal"><span class="card__ic">{ic('phone')}</span><h3>Na estrada</h3><p>O motorista lança pelo app e a informação chega na hora.</p></li>
      <li class="reveal"><span class="card__ic">{ic('dash')}</span><h3>No escritório</h3><p>Viagens, diesel, manutenção, estoque e fechamento integrados.</p></li>
      <li class="reveal"><span class="card__ic">{ic('trend')}</span><h3>Na decisão</h3><p>Resultado por caminhão e DRE do mês para decidir com segurança.</p></li>
    </ul>
    <p class="intro__scope reveal">Sistema, implantação e consultoria: tudo com a Lentz.</p>
  </div>
</section>

<!-- ============ COMO FUNCIONA ============ -->
<section class="slide flow module--darker" id="como-funciona" data-title="Como funciona">
  <div class="inner">
    <p class="script module__kicker reveal">como funciona</p>
    <h2 class="module__title reveal">Da estrada ao resultado, sem digitar duas vezes.</h2>
    <div class="flow__track">
      <div class="flow__line" aria-hidden="true"><i id="flowLine"></i></div>
      <ol class="flow__steps">{flow}</ol>
    </div>
  </div>
</section>
{modules_html}
<!-- ============ POR QUE VALE A PENA ============ -->
<section class="slide why module--dark" id="vale-a-pena" data-title="Por que vale a pena">
  <img class="wm wm--left" src="assets/simbolo-lentz.svg" alt="" aria-hidden="true">
  <div class="inner">
    <p class="script module__kicker reveal">por que vale a pena</p>
    <h2 class="module__title why__title reveal">O sistema se paga onde a transportadora mais perde dinheiro.</h2>
    <ul class="cards cards--4 cards--dark">{why}</ul>
  </div>
</section>

<!-- ============ SIMULADOR ============ -->
<section class="slide sim module--darker" id="simulador" data-title="Simulador de economia de diesel">
  <div class="inner sim__grid">
    <div class="sim__intro">
      <p class="script module__kicker reveal">simulador</p>
      <h2 class="module__title reveal">Quanto cada décimo de km/L vale para a sua frota?</h2>
      <p class="module__sub reveal">Ajuste os números da sua operação e veja a economia de diesel por mês e por ano.</p>
    </div>
    <form class="sim__form reveal" id="sim" autocomplete="off" onsubmit="return false">
      <label>Caminhões<input type="number" id="s-trucks" value="10" min="1" step="1" inputmode="numeric"></label>
      <label>Km rodados por caminhão/mês<input type="number" id="s-km" value="10000" min="0" step="100" inputmode="numeric"></label>
      <label>Média atual (km/L)<input type="number" id="s-avg" value="2.6" min="0.5" step="0.05" inputmode="decimal"></label>
      <label>Preço do diesel (R$/L)<input type="number" id="s-price" value="6.4" min="0" step="0.05" inputmode="decimal"></label>
      <label class="sim__range">Melhoria de média: <b id="s-gain-out">0,10 km/L</b>
        <input type="range" id="s-gain" min="0.05" max="0.30" step="0.01" value="0.10"></label>
    </form>
    <div class="sim__result reveal">
      <div><small>Litros economizados por mês</small><strong id="r-liters">1.425 L</strong></div>
      <div><small>Economia por mês</small><strong id="r-month">R$ 9.117</strong></div>
      <div><small>Economia por ano</small><strong id="r-year">R$ 109.404</strong></div>
      <p>Simulação ilustrativa. O resultado real depende da operação de cada transportadora.</p>
    </div>
  </div>
</section>

<!-- ============ NA PRÁTICA ============ -->
<section class="slide vs module--dark" id="na-pratica" data-title="Sem LENTZ × com LENTZ">
  <div class="inner">
    <p class="script module__kicker reveal">na prática</p>
    <h2 class="module__title reveal">De administrar a operação a administrar o negócio.</h2>
    <div class="vs__heads"><span>Sem a Lentz</span><span></span><span>Com a Lentz</span></div>
    <ul class="vs__list">{vs}</ul>
  </div>
</section>

<!-- ============ IMPLANTAÇÃO ============ -->
<section class="slide light light--impl" id="implantacao" data-title="Implantação">
  <div class="inner">
    <p class="script module__kicker reveal">implantação</p>
    <h2 class="light__title reveal">Você não fica sozinho com o sistema. A consultoria implanta junto.</h2>
    <p class="impl__lead reveal">A implantação do sistema e a consultoria também são com a Lentz. Quem criou o sistema é quem implanta e acompanha a sua operação.</p>
    <div class="tl">
      <div class="tl__line" aria-hidden="true"><i id="tlLine"></i></div>
      <ol class="tl__steps">{impl}</ol>
    </div>
    <p class="impl__foot reveal">Quer ir além do sistema? A Lentz Consultoria também atua em diagnóstico, custos, precificação de fretes, planejamento financeiro e expansão de frota.</p>
  </div>
</section>

<!-- ============ FAQ ============ -->
<section class="slide faq module--darker" id="faq" data-title="Perguntas frequentes">
  <div class="inner faq__grid">
    <div>
      <p class="script module__kicker reveal">perguntas frequentes</p>
      <h2 class="module__title reveal">O que os donos de transportadora mais perguntam.</h2>
    </div>
    <div class="faq__list">{faq}</div>
  </div>
</section>

<!-- ============ CONTATO ============ -->
<section class="slide end" id="contato" data-title="Contato">
  <img class="wm wm--end" src="assets/simbolo-lentz.svg" alt="" aria-hidden="true">
  <div class="end__inner reveal">
    <p class="script end__script">vamos conversar</p>
    <h2 class="end__title">Veja o sistema funcionando com a sua frota.</h2>
    <a class="btn btn--lg" href="{WA}" target="_blank" rel="noopener">Agende uma demonstração</a>
    <p class="end__contacts"><a href="{WA}" target="_blank" rel="noopener">(51) 99772-1001</a><i></i><span>lentzgestao.tech</span><i></i><span>Lentz Consultoria</span></p>
    <img class="end__logo" src="assets/logo-lentz-offwhite.svg" alt="LENTZ" width="120">
  </div>
</section>

</main>

<script src="main.js"></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(PAGE)
print('index.html gerado', len(PAGE))
