#include "RooDoubleVoigtian.h"

#include "TMath.h"

ClassImp(RooDoubleVoigtian)



RooDoubleVoigtian::RooDoubleVoigtian(

      const char *name,
      const char *title,

      RooAbsReal& _m,

      RooAbsReal& _m0,

      RooAbsReal& _sigma1,

      RooAbsReal& _width1,

      RooAbsReal& _sigma2,

      RooAbsReal& _width2,

      RooAbsReal& _frac

) :

RooAbsPdf(name,title),

m("m","m",this,_m),

m0("m0","m0",this,_m0),


sigma1("sigma1","sigma1",this,_sigma1),

width1("width1","width1",this,_width1),


sigma2("sigma2","sigma2",this,_sigma2),

width2("width2","width2",this,_width2),


frac("frac","frac",this,_frac)

{

}



RooDoubleVoigtian::RooDoubleVoigtian(

      const RooDoubleVoigtian& other,

      const char* name

) :

RooAbsPdf(other,name),

m("m",this,other.m),

m0("m0",this,other.m0),


sigma1("sigma1",this,other.sigma1),

width1("width1",this,other.width1),


sigma2("sigma2",this,other.sigma2),

width2("width2",this,other.width2),


frac("frac",this,other.frac)

{

}



Double_t RooDoubleVoigtian::evaluate() const
{

    double x = m-m0;


    double v1 =

        TMath::Voigt(

            x,

            sigma1,

            width1/2.

        );


    double v2 =

        TMath::Voigt(

            x,

            sigma2,

            width2/2.

        );


    double result =

        frac*v1

        +

        (1.-frac)*v2;


    return result;

}