// Finite exact small-integer controls; run: node finite_witness.mjs
// Same witness function executed in the connector session's JavaScript runtime.
function witness(){
  let counts={}; function check(group,pass){if(!pass)throw Error(group+" failed");counts[group]=(counts[group]||0)+1;}
  const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const bit=(m,i)=>(m>>i)&1;
  for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let y=0;y<16;y++){
    let constancy=true;
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(bit(a,i)===bit(a,j)&&bit(b,i)===bit(b,j)&&bit(y,i)!==bit(y,j))constancy=false;
    const table=new Map();let factor=true;
    for(let i=0;i<4;i++){const key=2*bit(a,i)+bit(b,i);if(table.has(key)&&table.get(key)!==bit(y,i))factor=false;table.set(key,bit(y,i));}
    check("target_factorization",constancy===factor);
  }
  const marg=p=>[p[0]+p[1],p[2]+p[3],p[0]+p[2],p[1]+p[3]];
  const aligned=[2,0,0,2], opposite=[0,2,2,0], independent=[1,1,1,1];
  check("paired_marginals",eq(marg(aligned),marg(opposite))&&eq(marg(aligned),marg(independent))&&!eq(aligned,opposite));
  const parity=p=>Array.from({length:8},(_,i)=>((bit(i,0)+bit(i,1)+bit(i,2))%2===p)?1:0);
  const pairMarg=p=>[[0,1],[0,2],[1,2]].map(([a,b])=>Array.from({length:4},(_,k)=>p.reduce((s,v,i)=>s+((2*bit(i,a)+bit(i,b)===k)?v:0),0)));
  check("triple_parity",eq(pairMarg(parity(0)),pairMarg(parity(1)))&&!eq(parity(0),parity(1)));
  const diff=parity(0).map((v,i)=>v-parity(1)[i]);
  check("triple_null_contrast",pairMarg(diff).flat().every(x=>x===0));
  // Uniform four-state ensemble; multiply every conditional mean by 4.
  const norm=v=>v.reduce((s,x)=>s+x*x,0);
  const proj=(v,part)=>part.map(c=>{let s=0,n=0;part.forEach((d,i)=>{if(c===d){s+=v[i];n++;}});return s*4/n;});
  const sub=(a,b)=>a.map((x,i)=>x-b[i]);
  for(let y=0;y<81;y++){let n=y;const v=Array.from({length:4},()=>{let a=n%3-1;n=Math.floor(n/3);return a;});const p0=proj(v,[0,0,0,0]),p1=proj(v,[0,0,1,1]),p2=v.map(x=>4*x);
    check("nested_projection",norm(sub(p2,p0))-norm(sub(p2,p1))===norm(sub(p1,p0)));
    check("haar_ledger",norm(p2)===norm(p0)+norm(sub(p1,p0))+norm(sub(p2,p1)));
  }
  // Exact integer polynomial derivative: 2 Phi(t)=(d+v*t)^2(w+h*t).
  for(let d=-3;d<=3;d++)for(let f=-3;f<=3;f++)for(let w=0;w<=4;w++)for(let h=-2;h<=2;h++){
    const gamma=2,v=f-gamma*d;
    const twiceLedger=2*d*w*f-2*gamma*d*w*d+h*d*d;
    const e=t=>(d+v*t)**2*(w+h*t);
    // centered difference at ±1 contains cubic; subtract the cubic term.
    const coeff=(e(1)-e(-1))/2-v*v*h;
    check("variable_weight_derivative",twiceLedger===coeff);
  }
  // Equal present output but future split; legality itself is part of the observation.
  const outputs=[0,0,1,0],next=[2,3,2,3],legal=[true,true,true,false];
  const sig=(i,part)=>`${outputs[i]}:${legal[i]}:${legal[i]?part[next[i]]:"NA"}`;
  function refine(part){const ids=new Map();return outputs.map((_,i)=>{const k=sig(i,part);if(!ids.has(k))ids.set(k,ids.size);return ids.get(k);});}
  const a=refine(outputs),b=refine(a);
  check("future_safe_split",outputs[0]===outputs[1]&&a[0]!==a[1]);
  check("legality_split",outputs[1]===outputs[3]&&a[1]!==a[3]);
  check("stable_partition",eq(b,refine(b)));
  check("wrong_source_control",[0,1].every(i=>outputs[i]===0)&&outputs[2]===1);
  return {status:"PASS",counts,total:Object.values(counts).reduce((a,b)=>a+b,0)};
}
console.log(JSON.stringify(witness(),null,2));
