#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
long long p(long long m,long long x){return ((m-2)*x*x-(m-4)*x)/2;}
int main(int argc,char**argv){
    const uint32_t N=argc>1?stoul(argv[1]):100000000;
    vector<uint8_t> base((size_t)N+1);
    for(long long z=0;p(5,z)<=N;++z)
        for(long long x=0,r=p(5,z);r+p(3,x)<=N;++x)base[r+p(3,x)]=1;
    for(long long z=-1;p(5,z)<=N;--z)
        for(long long x=0,r=p(5,z);r+p(3,x)<=N;++x)base[r+p(3,x)]=1;
    vector<uint32_t> missing;
    for(uint32_t n=0;n<=N;++n)if(!base[n])missing.push_back(n);
    cout<<"N="<<N<<" y=0 remaining="<<missing.size()<<endl;
    for(long long y=1;!missing.empty()&&p(57,y)<=N;++y){
        auto q=p(57,y);
        size_t before=missing.size();
        uint32_t first=missing.front();
        size_t w=0;
        for(uint32_t n:missing)if(n<q||!base[n-q])missing[w++]=n;
        missing.resize(w);
        if(y<=10||y%10==0||w<20)
            cout<<"y="<<y<<" newly="<<before-w<<" remaining="<<w<<" first_before="<<first
                <<(w?" first_after="+to_string(missing.front()):"")<<endl;
    }
    if(!missing.empty()){cout<<"FIRST GAP "<<missing.front()<<endl;return 1;}
}
