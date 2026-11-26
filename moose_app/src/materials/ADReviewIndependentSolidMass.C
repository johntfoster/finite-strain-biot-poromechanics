// SPDX-License-Identifier: Apache-2.0
#include "ADReviewIndependentSolidMass.h"

#include "metaphysicl/raw_type.h"

registerMooseObject("MulticomponentReactiveFlowApp", ADReviewIndependentSolidMass);

InputParameters
ADReviewIndependentSolidMass::validParams()
{
  InputParameters params = Material::validParams();
  params.addRequiredCoupledVar("density_field", "Independent Q2 partial-density ratio.");
  params.addClassDescription(
      "Comparison-only archived chain-rule solid mass field. "
      "The output is the current solid partial density divided "
      "by its reference value.");
  params.addParam<MaterialPropertyName>(
      "solid_jacobian_name", "solid_reference_J", "Solid-reference Jacobian J_s.");
  params.addParam<MaterialPropertyName>("solid_jacobian_rate_name",
                                        "solid_reference_J_dot",
                                        "Material time rate of J_s.");

  params.addParam<MaterialPropertyName>("reference_component_accumulation_name",
                                        "solid_component_reference_accumulation",
                                        "Output name for the normalized referential solid mass.");
  params.addParam<MaterialPropertyName>("reference_component_storage_rate_name",
                                        "solid_component_reference_storage_rate",
                                        "Output name for its material time rate.");
  return params;
}

ADReviewIndependentSolidMass::ADReviewIndependentSolidMass(
    const InputParameters & parameters)
  : Material(parameters),
    _density(adCoupledValue("density_field")),
    _density_dot(adCoupledDot("density_field")),
    _J(getADMaterialProperty<Real>("solid_jacobian_name")),
    _J_dot(getADMaterialProperty<Real>("solid_jacobian_rate_name")),
    _solid_spatial_mass_ratio(declareADProperty<Real>("solid_spatial_mass_ratio")),
    _solid_spatial_mass_ratio_dot(declareADProperty<Real>("solid_spatial_mass_ratio_dot")),
    _reference_component_accumulation(declareADProperty<Real>(
        getParam<MaterialPropertyName>("reference_component_accumulation_name"))),
    _reference_component_storage_rate(declareADProperty<Real>(
        getParam<MaterialPropertyName>("reference_component_storage_rate_name")))
{
}

void
ADReviewIndependentSolidMass::computeQpProperties()
{
  if (MetaPhysicL::raw_value(_J[_qp]) <= 0.0)
    mooseError(name(), ": requires a positive total Jacobian.");
  _solid_spatial_mass_ratio[_qp] = _density[_qp];
  _solid_spatial_mass_ratio_dot[_qp] = _density_dot[_qp];
  _reference_component_accumulation[_qp] = _J[_qp] * _solid_spatial_mass_ratio[_qp];
  _reference_component_storage_rate[_qp] = _J_dot[_qp] * _density[_qp] + _J[_qp] * _density_dot[_qp];
}
