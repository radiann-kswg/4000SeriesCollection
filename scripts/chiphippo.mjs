// Offline lookup against an external Chip Hippo checkout. No ledger access.
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const [root, ...queries] = process.argv.slice(2)
if (!root) throw Error('Pass the Chip Hippo checkout directory, then optional part numbers')
const { CHIP_DEFS } = await import(pathToFileURL(resolve(root, 'src/web/scripts/catalog/index.js')))
const rows = JSON.parse(readFileSync(new URL('../overview/4000_series_ic_overview.json', import.meta.url)))
const master = new Map(rows.map(row => [row.PartNumber, row]))
const models = new Map()
for (const { family, id } of CHIP_DEFS) {
  if (family !== 'CD4000') continue
  const number = id.match(/^CD(4[0-9]{3,4})U?B$/)?.[1]
  if (!number) throw Error('Review catalog entry: ' + id)
  const key = number
  if (models.has(key)) throw Error('Ambiguous model: ' + key)
  models.set(key, id)
}
if (!models.size) throw Error('No models found')

function lookup(input) {
  const q = input.trim().toUpperCase()
  const cd = q.match(/^CD(4[0-9]{3,4})(U?B)E?$/)
  if (!cd && !/^4[0-9]{3,4}$/.test(q)) return '要確認（汎用番号または CD 型番を指定）'
  const key = cd ? cd[1] : q
  const row = master.get(key)
  const model = models.get(key)
  if (!row) return 'マスター外 ' + (model ?? key)
  if (!model) return key + ' 未収録'
  if (cd && model !== 'CD' + key + cd[2]) return key + ' 世代不一致（要確認）'
  return [key, model, '候補', 'usage/parts/' + key + '/' + key + '.md', 'structures/parts/' + key + '.md'].join('  ')
}

if (queries.length) {
  for (const q of queries) console.log(q, lookup(q))
} else {
  const matches = [...models.keys()].filter(k => master.has(k))
  console.log('models', models.size, 'matched', matches.length, 'master', master.size)
  for (const key of models.keys()) console.log(lookup(key))
}
