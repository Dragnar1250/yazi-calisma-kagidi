import * as ResEdit from 'resedit'; import * as PELibrary from 'pe-library'; import fs from 'fs';
const [,, src, dst, ico] = process.argv;
const exe = PELibrary.NtExecutable.from(fs.readFileSync(src), {ignoreCert: true});
const res = PELibrary.NtExecutableResource.from(exe);
const iconFile = ResEdit.Data.IconFile.from(fs.readFileSync(ico));
const groups = ResEdit.Resource.IconGroupEntry.fromEntries(res.entries);
if (!groups.length) groups.push({id: 1, lang: 1033});
for (const g of groups) ResEdit.Resource.IconGroupEntry.replaceIconsForResource(res.entries, g.id, g.lang, iconFile.icons.map(i => i.data));
const vis = ResEdit.Resource.VersionInfo.fromEntries(res.entries);
for (const v of vis.slice(1)) {}
const vi = ResEdit.Resource.VersionInfo.fromEntries(res.entries)[0] || ResEdit.Resource.VersionInfo.createEmpty();
const V = (process.argv[5] || '1.0.0').split('.').map(Number); vi.setFileVersion(V[0], V[1], V[2], 0, 1033); vi.setProductVersion(V[0], V[1], V[2], 0, 1033);
for (const l of vi.getAllLanguagesForStringValues()) vi.removeAllStringValues(l);
vi.setStringValues({lang: 1033, codepage: 1200}, {FileDescription: 'Yazı Çalışma Kâğıdı', ProductName: 'Yazı Çalışma Kâğıdı', CompanyName: '', OriginalFilename: 'YaziCalismaKagidi.exe', InternalName: 'YaziCalismaKagidi', LegalCopyright: 'Harfler: MEB TemelYazi (HBY Tasarım)', FileVersion: process.argv[5] || '1.0.0', ProductVersion: process.argv[5] || '1.0.0'});
vi.outputToResourceEntries(res.entries);
res.outputResource(exe);
fs.writeFileSync(dst, Buffer.from(exe.generate()));
console.log('icon groups', groups.length, 'ok');
