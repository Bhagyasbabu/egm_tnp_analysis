#ifndef ROO_DOUBLE_CB_SHAPE
#define ROO_DOUBLE_CB_SHAPE

#include "RooAbsPdf.h"
#include "RooAbsArg.h"
#include "RooRealProxy.h"
#include "RooRealVar.h"
#include "RooAbsReal.h"

class RooDoubleCBShape : public RooAbsPdf {

public:

  RooDoubleCBShape() {}

  RooDoubleCBShape(
      const char *name,
      const char *title,

      RooAbsReal& _m,
      RooAbsReal& _m0,

      RooAbsReal& _sigma,

      RooAbsReal& _alphaL,
      RooAbsReal& _nL,

      RooAbsReal& _alphaR,
      RooAbsReal& _nR
  );

  RooDoubleCBShape(
      const RooDoubleCBShape& other,
      const char* name=0
  );

  virtual TObject* clone(const char* newname) const {
      return new RooDoubleCBShape(*this,newname);
  }

  inline virtual ~RooDoubleCBShape(){}

  Double_t evaluate() const;

protected:

  RooRealProxy m;
  RooRealProxy m0;

  RooRealProxy sigma;

  RooRealProxy alphaL;
  RooRealProxy nL;

  RooRealProxy alphaR;
  RooRealProxy nR;

private:

  ClassDef(RooDoubleCBShape,1)

};

#endif