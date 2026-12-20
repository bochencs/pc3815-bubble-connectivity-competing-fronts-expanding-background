// First winding of two thermal episodes. Independent Poisson times and center coordinates.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <queue>
#include <random>
#include <vector>
#include <cassert>
using namespace std;
using I = array<int,3>;
I operator+(I a, I b) { for (int k=0;k<3;k++) a[k]+=b[k]; return a; }
I operator-(I a, I b) { for (int k=0;k<3;k++) a[k]-=b[k]; return a; }
struct Vertex { array<double,3> x; double born; };
struct Edge { int i,j; I move; double contact; };
struct UF {
  vector<int> p;
  vector<I> dx;
  UF(int n):p(n,-1),dx(n){}
  int root(int i) {
    if (p[i]<0) return i;
    int j=p[i]; int r=root(j); dx[i]=dx[i]+dx[j]; return p[i]=r;
  }
  bool close(const Edge &e) {
    int a=root(e.i),b=root(e.j);
    I o=e.move+dx[e.i]-dx[e.j];
    if(a==b) return o!=I{};
    if(p[a]>p[b]) {swap(a,b);o=I{}-o;}
    p[a]+=p[b]; p[b]=a;dx[b]=o;
    return false;
  }
};
struct Grid {
 int n; double side; vector<vector<int>> block;
 int id(I a) const{return ((a[0]+n)%n*n+(a[1]+n)%n)*n+(a[2]+n)%n;}
 I box(const Vertex& v)const {
   I a; for(int k=0;k<3;k++)a[k]=int(v.x[k]/side);return a;
 }
 Grid(const vector<Vertex>& v,int first,int last,double L,double reach):
      n(max(3,int(floor(L/reach)))),side(L/n),block(n*n*n) {
    assert(n==3||side>=reach-1e-14);
    for(int i=first;i<last;i++)block[id(box(v[i]))].push_back(i);
 }
};
void trial_edges(const vector<Vertex> &v,int a,int b,int c,int d,
                 double L,double stop,double reach,vector<Edge> &E) {
 Grid box(v,c,d,L,reach);
 for(int i=a;i<b;i++){
   I bi=box.box(v[i]);
   for(int s=-1;s<=1;s++)for(int t=-1;t<=1;t++)for(int u=-1;u<=1;u++)
   for(int j:box.block[box.id(bi+I{s,t,u})]){
     if(j<=i)continue;
     double d2=0;
     I q{};
     for(int k=0;k<3;k++){
       double x=v[j].x[k]-v[i].x[k];
       q[k]=int(x<-L/2)-int(x>L/2);
       x+=q[k]*L;d2+=x*x;
     }
     double r=2*stop-v[i].born-v[j].born;
     if(d2<=r*r) E.push_back({i,j,q,max({v[i].born,v[j].born,
                              (v[i].born+v[j].born+sqrt(d2))/2})});
   }
 }
}
bool winding_bfs(const vector<Vertex>& v, double L,double time){
  int n=int(v.size());vector<int> seen(n);vector<I> lift(n);queue<int> z;
  for(int i=0;i<n;i++)if(!seen[i]&&v[i].born<=time) {
    z.push(i);seen[i]=1;
    while(!z.empty()) {
      int a=z.front();z.pop();
      for(int b=0;b<n;b++)if(a!=b&&v[b].born<=time){
        double radius=2*time-(v[a].born+v[b].born),dist=0;I delta{};
        for(int k=0;k<3;k++) {
          double x=v[a].x[k]-v[b].x[k];
          delta[k]=int(round(x/L)); dist+=pow(remainder(x,L),2);
        }
        if(dist>radius*radius)continue;
        I target=lift[a]+delta;
        if(!seen[b]){seen[b]=1;lift[b]=target;z.push(b);}
        else if(target!=lift[b])return true;
      }
    }
  }
  return false;
}
double winding(const vector<Vertex>& v,int n1,double L,
               double shift,double stop,bool check) {
  int n=v.size();assert(stop<L/4&&stop>=shift+.85);
  vector<Edge> E;
  trial_edges(v,0,n1,0,n1,L,stop,2*stop,E);
  trial_edges(v,0,n1,n1,n,L,stop,2*stop-.76-shift,E);
  trial_edges(v,n1,n,n1,n,L,stop,2*(stop-.76-shift),E);
  sort(E.begin(),E.end(),[](const Edge& e,const Edge& f){return e.contact<f.contact;});
  UF u(n);double hit=-1;
  for(auto &e:E)if(u.close(e)){hit=e.contact;break;}
  if(check){
    if(hit>0){assert(!winding_bfs(v,L,hit-1e-8));assert(winding_bfs(v,L,hit+1e-8));}
    else assert(!winding_bfs(v,L,stop));
  }
  return hit;
}
double mean_cube(double u,double a,double b) {
  double x=max(0.,u-a),y=max(0.,u-b);
  return (pow(x,4)-pow(y,4))/(4*(b-a));
}
int main(int argc,char**argv) {
  if(argc!=4)return 2;
  double L=atof(argv[1]); int ntrials=atoi(argv[2]),ncheck=atoi(argv[3]);
  mt19937_64 rng(3815000+int(1000*L));
  auto rnd=[&](){return (rng()>>11)*0x1p-53;};
  constexpr double V=4*3.14159265358979323846/3;
  // Generate counts by inverse time change to avoid platform-dependent std::poisson_distribution.
  auto batch=[&](vector<Vertex>& v,double rate,double a,double b){
    double remain=L*L*L*rate/V;
    while((remain+=log1p(-rnd()))>0)
      v.push_back({{L*rnd(),L*rnd(),L*rnd()},a+(b-a)*rnd()});
  };
  puts("side,trial,pause,n1,n2,first,void");
  for(int i=0;i<ntrials;i++){
    vector<Vertex> v;
    batch(v,.18,.02,.10);int n=v.size();batch(v,20,.76,.84);
    for(double lag:{0.,.22,.65}){
      double h=winding(v,n,L,lag,1.105+lag,i<ncheck);
      double F=h<0?-1:exp(-.18*mean_cube(h,.02,.1)-20*mean_cube(h,.76+lag,.84+lag));
      printf("%.0f,%d,%.2f,%d,%d,%.12g,%.12g\n",L,i,lag,n,int(v.size())-n,h,F);
      if(lag==0 || lag==.22)for(size_t j=n;j<v.size();j++)v[j].born+=(lag==0?.22:.43);
    }
  }
}
