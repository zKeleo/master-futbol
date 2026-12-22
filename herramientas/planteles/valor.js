function valorDe(lv,te,e,t){const V=[[18,300],[30,2e3],[40,6e3],[50,4e4],[61,2.5e5],[68,1e6],[74,3.5e6],[79,1.2e7],[84,4.6e7],[90,6.5e7],[94,13e7],[97,21.52e7],[99,2.8e8]],A=[[16,1.25],[21,1.443],[24,1.39],[27,1.139],[29,0.95],[31,0.528],[33,0.414],[36,.11],[42,.03]];
  const inter=(P,x,lg)=>{x=Math.max(P[0][0],Math.min(P[P.length-1][0],x));for(let i=1;i<P.length;i++)if(x<=P[i][0]){const[a,p]=P[i-1],[c,q]=P[i],k=(x-a)/(c-a);return lg?p*Math.pow(q/p,k):p+(q-p)*k;}return P[P.length-1][1];};
  const c=contClub(t.p),m=c==='S'?(t.p==='BRA'?.7:.45):t.p==='ENG'&&t.lv>=62?1.271:/^(ESP|ITA|GER|FRA)$/.test(t.p)&&t.lv>=62?1:.8;
  return inter(V,lv+(te-lv)*.4,1)*inter(A,e)*m;}
