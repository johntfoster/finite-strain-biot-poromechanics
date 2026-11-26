// SPDX-License-Identifier: Apache-2.0
#pragma once
#include "ADKernel.h"
/** Diagnostic-only archived storage rate with the original constant scaling. */
class ReviewSolidRate : public ADKernel
{
public:
  static InputParameters validParams();
  ReviewSolidRate(const InputParameters &);
protected:
  ADReal computeQpResidual() override;
  const ADMaterialProperty<Real> & _rate;
  const Real _scale;
};
/** Matched fluid residuals: only the storage discretization changes. */
class ReviewFluidBalance : public ADKernel
{
public:
  static InputParameters validParams();
  ReviewFluidBalance(const InputParameters &);
protected:
  ADReal computeQpResidual() override;
  const ADMaterialProperty<Real> & _rate;
  const ADMaterialProperty<Real> & _mass;
  const MaterialProperty<Real> & _old;
  const ADMaterialProperty<RealVectorValue> & _flux;
  const Real _scale;
  const bool _conservative;
};
