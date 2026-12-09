#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

/* Independent floating point continuous-time recursion; capped cumulative
   load counts are the state.  The original rational solver is the oracle
   for small instances. */
int main(int argc, char **argv) {
    if (argc != 5) { fprintf(stderr,"usage: exact_dp n g m replacement\n"); return 2; }
    int n=atoi(argv[1]),g=atoi(argv[2]),m=atoi(argv[3]),rep=atoi(argv[4]);
    if(n<1||g<1||m<1||m>3||(!rep&&g>n)) return 2;
    double *F=calloc(n+1,sizeof(double));
    for(int k=1;k<=n;k++) {
        double avoid=1;
        if(rep) avoid=pow(1.0-(double)k/n,g);
        else for(int j=0;j<g;j++) avoid*= k>n-j ? 0 : (double)(n-k-j)/(n-j);
        F[k]=n*(1-avoid)/g;
    }
    size_t size=m==3 ? ((size_t)(n+1)*(n+2))/2 : (size_t)n+1;
    double *M=calloc(size,sizeof(double)),*V=calloc(size,sizeof(double));
    if(!F||!M||!V) return 3;
    if(m==1) for(int k=1;k<=n;k++) {
        M[k]=M[k-1]+1/F[k]; V[k]=V[k-1]+1/(F[k]*F[k]);
    }
    if(m==2) for(int b=1;b<=n;b++) for(int a=0;a<=b;a++) {
        double w=F[a]/F[b], next0=a ? M[a-1] : 0, next1=a<b ? M[a] : 0;
        double vb0=a ? V[a-1] : 0, vb1=a<b ? V[a] : 0;
        double avg=w*next0+(1-w)*next1;
        M[a]=avg+1/F[b];
        V[a]=1/(F[b]*F[b])+w*(vb0+(next0-avg)*(next0-avg))+(1-w)*(vb1+(next1-avg)*(next1-avg));
    }
    if(m==3) for(int c=1;c<=n;c++) for(int b=0;b<=c;b++) for(int a=0;a<=b;a++) {
        size_t z=(size_t)b*(b+1)/2+a, z0=a ? z-1 : 0, z1=b ? (size_t)(b-1)*b/2+a : 0;
        double w0=F[a]/F[c],w1=(F[b]-F[a])/F[c],w2=(F[c]-F[b])/F[c];
        double y0=a ? M[z0] : 0,y1=a<b ? M[z1] : 0,y2=b<c ? M[z] : 0;
        double v0=a ? V[z0] : 0,v1=a<b ? V[z1] : 0,v2=b<c ? V[z] : 0;
        double avg=w0*y0+w1*y1+w2*y2;
        M[z]=avg+1/F[c];
        V[z]=1/(F[c]*F[c])+w0*(v0+(y0-avg)*(y0-avg))+w1*(v1+(y1-avg)*(y1-avg))+w2*(v2+(y2-avg)*(y2-avg));
    }
    size_t idx=m==3 ? size-1 : (size_t)n;
    printf("{\"n\":%d,\"g\":%d,\"m\":%d,\"replacement\":%d,\"mean_scaled\":%.14g,\"variance_poissonized\":%.14g,\"variance_discrete_scaled\":%.14g}\n",n,g,m,rep,M[idx],V[idx],V[idx]-(double)g/n*M[idx]);
    free(F);free(M);free(V);
    return 0;
}
