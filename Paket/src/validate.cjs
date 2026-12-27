const fs=require('node:fs'),path=require('node:path'),validator=require('gltf-validator')
const root=process.argv[2]||'.'
async function main(){
 const records=JSON.parse(fs.readFileSync(path.join(root,'modeller.json'),'utf8'))
 const result={version:validator.version(),models:records.length,files:0,errors:0,warnings:0,info:0,byCode:{},tris:[0,0]}
 for(const asset of records){
  for(let i=0;i<2;i++){
   const name=asset.id+'.glb',file=path.join(root,'GLB','LOD'+i,name)
   const bytes=fs.readFileSync(file)
   const doc=JSON.parse(bytes.subarray(20,20+bytes.readUInt32LE(12)).toString())
   const prim=doc.meshes[0].primitives[0],count=doc.accessors[prim.indices].count/3
   if(doc.meshes.length!=1||doc.materials.length!=1||doc.meshes[0].primitives.length!=1||['TANGENT','TEXCOORD_0','COLOR_0','NORMAL','POSITION'].some(k=>prim.attributes[k]===undefined)||!doc.materials[0].normalTexture||!doc.materials[0].pbrMetallicRoughness.metallicRoughnessTexture||count!=asset.triangles[i])throw Error(file)
   let r=await validator.validateBytes(new Uint8Array(bytes),{uri:name,maxIssues:10000})
   for(const issue of r.issues.messages) result.byCode[issue.code]=(result.byCode[issue.code]||0)+1
   if(r.issues.numErrors+r.issues.numWarnings>0)console.log(file,r.issues.messages.slice(0,2))
   result.files++;result.errors+=r.issues.numErrors;result.warnings+=r.issues.numWarnings;result.info+=r.issues.numInfos;result.tris[i]+=count
  }
 }
 console.log(result)
 fs.writeFileSync(path.join(root,'kontroll.json'),JSON.stringify(result,null,2))
 if(result.errors)process.exitCode=1
}
main().catch(e=>{console.error(e);process.exitCode=1})
