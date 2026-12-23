// Importa as bases de perguntas e respostas do webPosto no MongoDB do IntelliCall.
//
// Antes: crie no painel uma base de conhecimento chamada MODELO, com 1 pergunta e 1 resposta.
// O script copia a estrutura dessa base (dono, campos, formato das perguntas) para cada base nova.
//
// Uso na VPS (teste, não grava nada):
//   ARQUIVO=/root/importacao-mongo.json mongosh intellicall-ai --quiet scripts/importar_kb_mongo.js
// Para gravar de verdade:
//   GRAVAR=1 ARQUIVO=/root/importacao-mongo.json mongosh intellicall-ai --quiet importar_kb_mongo.js
// Opcional: MODELO=nome-da-base-modelo  SUBSTITUIR=1 (apaga e recria bases com o mesmo nome)

const fs = require('fs');
const ARQUIVO = process.env.ARQUIVO || '/root/importacao-mongo.json';
const NOME_MODELO = process.env.MODELO || 'MODELO';
const GRAVAR = process.env.GRAVAR === '1';
const SUBSTITUIR = process.env.SUBSTITUIR === '1';

function fail(msg) { print('ERRO: ' + msg); quit(1); }

// 1) acha a coleção e a base modelo
let coll = null, modelo = null, campoNome = null;
const candidatas = db.getCollectionNames().filter(n => /knowledge|kb/i.test(n));
if (!candidatas.length) fail('nenhuma coleção com "knowledge" no nome. Coleções: ' + db.getCollectionNames().join(', '));
for (const n of candidatas) {
  for (const k of ['name', 'title', 'nome', 'kbName']) {
    const esc = NOME_MODELO.trim().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const d = db.getCollection(n).findOne({ [k]: { $regex: '^\\s*' + esc + '\\s*$', $options: 'i' } });
    if (d) { coll = db.getCollection(n); modelo = d; campoNome = k; break; }
  }
  if (modelo) break;
}
if (!modelo) {
  print(`ERRO: base "${NOME_MODELO}" não encontrada. Bases que existem hoje:`);
  for (const n of candidatas) db.getCollection(n).find({}, { name: 1, title: 1 }).forEach(d => print('  - ' + (d.name || d.title)));
  print('Crie no painel uma base chamada MODELO com 1 pergunta, ou rode com MODELO="nome de uma base acima".');
  quit(1);
}

// 2) acha o campo das perguntas: lista de objetos com dois textos
let campoFaq = null, campoP = null, campoR = null, faqModelo = null;
for (const [k, v] of Object.entries(modelo)) {
  if (Array.isArray(v) && v.length && typeof v[0] === 'object' && v[0] !== null) {
    const keys = Object.keys(v[0]).filter(x => typeof v[0][x] === 'string');
    const p = keys.find(x => /question|pergunta|^q$/i.test(x));
    const r = keys.find(x => /answer|resposta|^a$/i.test(x));
    if (p && r) { campoFaq = k; campoP = p; campoR = r; faqModelo = v[0]; break; }
  }
}
if (!campoFaq) fail('não achei a lista de perguntas na base MODELO. Confira se ela tem 1 pergunta com resposta.\nCampos: ' + Object.keys(modelo).join(', '));

const campoDesc = Object.keys(modelo).find(k => /^(description|descricao|desc)$/i.test(k));
const camposLimpar = Object.keys(modelo).filter(k => typeof modelo[k] === 'string' && /basic|other|info|notes/i.test(k));
const camposData = Object.keys(modelo).filter(k => modelo[k] instanceof Date);

print(`Coleção: ${coll.getName()} | nome: ${campoNome} | perguntas: ${campoFaq}[].${campoP}/${campoR}` +
      (campoDesc ? ` | descrição: ${campoDesc}` : '') +
      (camposLimpar.length ? ` | limpar: ${camposLimpar.join(',')}` : '') +
      (camposData.length ? ` | datas: ${camposData.join(',')}` : ''));

// 3) monta as bases
const bases = JSON.parse(fs.readFileSync(ARQUIVO, 'utf8'));
let criadas = 0, puladas = 0, total = 0;
for (const b of bases) {
  const existe = coll.findOne({ [campoNome]: b.nome });
  if (existe && !SUBSTITUIR) { print(`= já existe, pulando: ${b.nome}`); puladas++; continue; }

  const doc = Object.assign({}, modelo);   // mantém dono, ObjectId e datas do modelo
  delete doc._id;
  if ('__v' in doc) doc.__v = 0;
  doc[campoNome] = b.nome;
  if (campoDesc) doc[campoDesc] = b.descricao;
  for (const k of camposLimpar) doc[k] = '';
  for (const k of camposData) doc[k] = new Date();
  doc[campoFaq] = b.faqs.map(f => {
    const item = {};
    for (const [k, v] of Object.entries(faqModelo)) {
      if (k === '_id') item._id = new ObjectId();
      else if (k === 'id' && typeof v === 'string') item.id = new ObjectId().toString();
      else item[k] = v;
    }
    item[campoP] = f.pergunta;
    item[campoR] = f.resposta;
    return item;
  });

  if (!GRAVAR) {
    if (criadas === 0) {
      const amostra = Object.assign({}, doc, { [campoFaq]: doc[campoFaq].slice(0, 1) });
      print('\nExemplo da primeira base (só a 1ª pergunta):'); printjson(amostra); print('');
    }
    print(`+ (teste) ${b.nome}: ${b.faqs.length} perguntas`);
  } else {
    if (existe) coll.deleteOne({ _id: existe._id });
    coll.insertOne(doc);
    print(`+ criada: ${b.nome}: ${b.faqs.length} perguntas`);
  }
  criadas++; total += b.faqs.length;
}
print(`\n${GRAVAR ? 'Gravado' : 'TESTE (nada gravado)'}: ${criadas} bases, ${total} perguntas, ${puladas} puladas.`);
if (!GRAVAR) print('Se o exemplo acima estiver certo, rode de novo com GRAVAR=1 no início do comando.');
