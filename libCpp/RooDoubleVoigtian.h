#ifndef ROO_DOUBLE_VOIGTIAN
#define ROO_DOUBLE_VOIGTIAN

#include "RooAbsPdf.h"
#include "RooAbsArg.h"
#include "RooRealProxy.h"
#include "RooRealVar.h"
#include "RooAbsReal.h"

class RooDoubleVoigtian : public RooAbsPdf {

public:

  RooDoubleVoigtian(){}

  RooDoubleVoigtian(

      const char *name,
      const char *title,

      RooAbsReal& _m,

      RooAbsReal& _m0,

      RooAbsReal& _sigma1,
      RooAbsReal& _width1,

      RooAbsReal& _sigma2,
      RooAbsReal& _width2,

      RooAbsReal& _frac

  );


  RooDoubleVoigtian(

      const RooDoubleVoigtian& other,

      const char* name=0

  );



  virtual TObject* clone(const char* newname) const {

      return new RooDoubleVoigtian(*this,newname);

  }


  inline virtual ~RooDoubleVoigtian(){}


  Double_t evaluate() const;


protected:

  RooRealProxy m;

  RooRealProxy m0;


  RooRealProxy sigma1;

  RooRealProxy width1;


  RooRealProxy sigma2;

  RooRealProxy width2;


  RooRealProxy frac;


private:

  ClassDef(RooDoubleVoigtian,1)

};

#endif