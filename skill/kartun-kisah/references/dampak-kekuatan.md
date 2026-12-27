# Dampak kekuatan ke lawan

Tambahkan `"dampak": 1` pada `lakon`. Serangan terakhir tiap jurus lalu memberi efek ke lawan (`engine/dampak.js`): gerak korban dan gambarnya. Matikan untuk satu jurus dengan `"dampak": false` pada urutan.

| Petarung | Efek |
|---|---|
| guntur | menyetrum |
| bara | membakar |
| bayu | menghempas, lawan berputar |
| tirta | menggulung dan menenggelamkan |
| rimba | akar mengikat dan mengangkat |
| upas | meracuni |
| wira | tanah menjepit |
| salju | membekukan |
| surya | menyilaukan |
| malam | tangan bayangan mencengkeram |
| kawah | magma meletus |
| dalang | benang mengendalikan |
| baja | gelombang kejut |
| mira | pasif: memantulkan serangan ke penyerang |
| liuk | pasif: serangan meleset, penyerang kebingungan |
| gema | meniru efek milik lawan |

## Luas menurut evolusi
`bentuk` penyerang (atau pemakai pasif) menentukan jangkauan: 1 hanya sekitar lawan, 2 lebih lebar, 3 memenuhi arena dan mewarnai suasana.

## Catatan
- Saat menyerang sendiri, mira dan liuk tidak memberi efek tambahan; keduanya hanya bekerja saat diserang.
- Contoh lengkap: `contoh/dampak_kekuatan.json` (16 petarung, evolusi 1 dan 3).
