#include <iostream>
#include <string>
bool contem(std::string s,std::string t){return s.find(t)!=std::string::npos;}
int main(){std::cout<<(contem("/bet","bet")&&contem("/.env",".env")?"Morfeu C++ ok":"falha")<<"\n";}
