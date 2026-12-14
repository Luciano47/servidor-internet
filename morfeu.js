// Morfeu JS
const BETS=["bet","aposta","casino","tigrinho"];
const ehBet=u=>BETS.some(b=>u.toLowerCase().includes(b));
const bloqueado=p=>[".env","secret","token"].some(s=>p.toLowerCase().includes(s));
if(require.main===module){console.log(ehBet("/bet")&&bloqueado("/.env")?"Morfeu JS ok":"falha")}
module.exports={ehBet,bloqueado};
