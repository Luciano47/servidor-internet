<?php
function ehBet($u){foreach(["bet","aposta","casino","tigrinho"] as $b) if(stripos($u,$b)!==false) return true; return false;}
function bloqueado($p){foreach([".env","secret","token"] as $s) if(stripos($p,$s)!==false) return true; return false;}
if(basename(__FILE__)==basename($_SERVER["SCRIPT_FILENAME"]??"")) echo (ehBet("/bet")&&bloqueado("/.env"))?"Morfeu PHP ok\n":"falha\n";
