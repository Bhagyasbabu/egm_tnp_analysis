#include "RooDCB.h"

#include "TMath.h"

ClassImp(RooDoubleCBShape)



RooDoubleCBShape::RooDoubleCBShape(

    const char *name,
    const char *title,

    RooAbsReal& _m,
    RooAbsReal& _m0,

    RooAbsReal& _sigma,

    RooAbsReal& _alphaL,
    RooAbsReal& _nL,

    RooAbsReal& _alphaR,
    RooAbsReal& _nR

) :

RooAbsPdf(name,title),

m("m","m",this,_m),

m0("m0","m0",this,_m0),

sigma("sigma","sigma",this,_sigma),

alphaL("alphaL","alphaL",this,_alphaL),

nL("nL","nL",this,_nL),

alphaR("alphaR","alphaR",this,_alphaR),

nR("nR","nR",this,_nR)

{
}



RooDoubleCBShape::RooDoubleCBShape(

      const RooDoubleCBShape& other,
      const char* name

) :

RooAbsPdf(other,name),

m("m",this,other.m),

m0("m0",this,other.m0),

sigma("sigma",this,other.sigma),

alphaL("alphaL",this,other.alphaL),

nL("nL",this,other.nL),

alphaR("alphaR",this,other.alphaR),

nR("nR",this,other.nR)

{
}



Double_t RooDoubleCBShape::evaluate() const
{

    double t = (m-m0)/sigma;

    double absAlphaL = fabs((double)alphaL);

    double absAlphaR = fabs((double)alphaR);

    double result;


    //-------------------------
    // Left power-law tail
    //-------------------------

    if (t < -absAlphaL) {

        double A =

            TMath::Power(
                nL/absAlphaL,
                nL
            )

            *

            exp(
                -0.5*
                absAlphaL*
                absAlphaL
            );


        double B =

            nL/absAlphaL

            -

            absAlphaL;


        result =

            A

            /

            TMath::Power(
                B-t,
                nL
            );

    }


    //-------------------------
    // Gaussian core
    //-------------------------

    else if (t <= absAlphaR) {

        result =

            exp(
                -0.5*t*t
            );

    }


    //-------------------------
    // Right power-law tail
    //-------------------------

    else {

        double A =

            TMath::Power(
                nR/absAlphaR,
                nR
            )

            *

            exp(
                -0.5*
                absAlphaR*
                absAlphaR
            );


        double B =

            nR/absAlphaR

            -

            absAlphaR;


        result =

            A

            /

            TMath::Power(
                B+t,
                nR
            );

    }

    return result;

}