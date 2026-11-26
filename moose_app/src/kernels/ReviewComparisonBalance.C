// SPDX-License-Identifier: Apache-2.0
#include "ReviewComparisonBalance.h"
registerMooseObject("MulticomponentReactiveFlowApp", ReviewSolidRate);
registerMooseObject("MulticomponentReactiveFlowApp", ReviewFluidBalance);
InputParameters
ReviewSolidRate::validParams()
{
  auto p = ADKernel::validParams();
  p.addRequiredParam<Real>("scale", "Constant residual scaling used in the archive.");
  return p;
}
ReviewSolidRate::ReviewSolidRate(const InputParameters & p)
  : ADKernel(p), _rate(getADMaterialProperty<Real>("solid_component_reference_storage_rate")),
    _scale(getParam<Real>("scale")) {}
ADReal
ReviewSolidRate::computeQpResidual()
{
  return _scale * _test[_i][_qp] * _rate[_qp];
}
InputParameters
ReviewFluidBalance::validParams()
{
  auto p = ADKernel::validParams();
  p.addRequiredParam<Real>("scale", "Common inverse fluid reference density.");
  p.addParam<bool>("conservative", false, "Use complete mass backward difference.");
  return p;
}
ReviewFluidBalance::ReviewFluidBalance(const InputParameters & p)
  : ADKernel(p), _rate(getADMaterialProperty<Real>("water_reference_storage_rate")),
    _mass(getADMaterialProperty<Real>("fluid_mass")),
    _old(getMaterialPropertyOld<Real>("fluid_mass")),
    _flux(getADMaterialProperty<RealVectorValue>("mass_flux")),
    _scale(getParam<Real>("scale")), _conservative(getParam<bool>("conservative")) {}
ADReal
ReviewFluidBalance::computeQpResidual()
{
  const ADReal storage = _conservative ? (_mass[_qp] - _old[_qp]) / _dt : _rate[_qp];
  return _scale * (_test[_i][_qp] * storage - _grad_test[_i][_qp] * _flux[_qp]);
}
