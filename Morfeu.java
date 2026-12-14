public class Morfeu{
 static boolean ehBet(String u){u=u.toLowerCase();return u.contains("bet")||u.contains("aposta")||u.contains("casino");}
 static boolean bloqueado(String p){p=p.toLowerCase();return p.contains(".env")||p.contains("secret");}
 public static void main(String[]a){System.out.println(ehBet("/bet")&&bloqueado("/.env")?"Morfeu Java ok":"falha");}
}
