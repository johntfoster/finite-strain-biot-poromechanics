# Dimensionless equivalent: stress unit 1 GPa, density unit 1000 kg/m^3.
# Water-filled Mandel consolidation on the solid reference configuration.
# The quarter-domain uses Q2 displacement and continuous Q1 pore pressure.
# Comparison A retains an independent Q2 partial-density field with chain-rule storage.

mesh_nx := 4
mesh_ny := 1
stiffness_scale_pa := 1
initial_solid_volume_fraction := 0.9
skeleton_bulk_modulus_pa := '${fparse 1.0*stiffness_scale_pa}'
skeleton_shear_modulus_pa := '${fparse 0.75*stiffness_scale_pa}'
mineral_bulk_modulus_pa := '${fparse 2.5*stiffness_scale_pa}'
water_bulk_modulus_pa := '${fparse 8.0*stiffness_scale_pa}'
water_density_kg_m3 := 1
water_viscosity_pa_s := 1e-3
water_permeability_m2 := '${fparse 1.5*water_viscosity_pa_s/stiffness_scale_pa}'

[Mesh]
  type = GeneratedMesh
  dim = 2
  xmin = 0
  xmax = 1
  ymin = 0
  ymax = 0.1
  nx = ${mesh_nx}
  ny = ${mesh_ny}
  elem_type = QUAD9
[]

[Variables]
  [density_field]
    family = LAGRANGE
    order = SECOND
    initial_condition = 1
  []
  [ux]
    family = LAGRANGE
    order = SECOND
  []
  [uy]
    family = LAGRANGE
    order = SECOND
  []
  [p]
    family = LAGRANGE
    order = FIRST
  []
[]

[AuxVariables]
  [water_reaction]
    family = LAGRANGE
    order = FIRST
  []
  [biot_coefficient_state]
    family = MONOMIAL
    order = CONSTANT
  []
  [solid_intrinsic_density_ratio_state]
    family = MONOMIAL
    order = CONSTANT
  []
  [solid_volume_fraction_state]
    family = MONOMIAL
    order = CONSTANT
  []
[]

[ICs]
[]

[Functions]
  [zero]
    type = ParsedFunction
    expression = '0'
  []
  [top_displacement]
    type = ParsedFunction
    expression = '-0.01*min(t/0.2,1)'
  []
[]

[Materials]
  [reference_balance_state]
    type = ADReferenceBalanceState
  []
  [solid_kinematics]
    type = ADSolidReferenceKinematics
    displacements = 'ux uy'
  []
  [solid_spatial_mass]
    type = ADReviewIndependentSolidMass
    density_field = density_field
  []
  [double_prime_skeleton_stress]
    type = ADVolumetricBarotropicSkeletonStressMaterial
    equivalent_pressure = p
    shear_modulus = ${skeleton_shear_modulus_pa}
    skeleton_bulk_modulus = ${skeleton_bulk_modulus_pa}
    mineral_bulk_modulus = ${mineral_bulk_modulus_pa}
    reference_solid_volume_fraction = ${initial_solid_volume_fraction}
  []
  [local_solid_state]
    type = ADLocalElasticMineralBiotMaterial
    finite_difference_step = 1e-5
    biot_finite_difference_name = biot_fixed_pressure_fd_check
    skeleton_bulk_modulus = ${skeleton_bulk_modulus_pa}
    pressure = p
    mineral_bulk_modulus = ${mineral_bulk_modulus_pa}
    reference_solid_volume_fraction = ${initial_solid_volume_fraction}
    biot_coefficient_name = solid_biot_coefficient
    intrinsic_specific_volume_jacobian_tangent_name = elastic_specific_volume_jacobian_tangent
  []
  [solid_reference_accumulation_for_biot]
    type = ADParsedMaterial
    material_property_names = solid_component_reference_accumulation
    property_name = solid_reference_accumulation_for_biot
    constant_names = phi0
    constant_expressions = ${initial_solid_volume_fraction}
    expression = 'phi0*solid_component_reference_accumulation'
  []
  [implicit_state_selectors]
    type = ADGenericConstantMaterial
    prop_names = 'implicit_state_zero implicit_state_one'
    prop_values = '0 1'
  []
  [constrained_biot_state]
    type = ADConstrainedSkeletonBiotMaterial
    biot_coefficient_name = solid_biot_implicit_diagnostic
    constraint_residual_names = 'solid_local_material_mass_constraint solid_mineral_eos_constraint'
    implicit_state_symbols = 'solid_intrinsic_density_ratio solid_volume_fraction'
    constraint_residual_scales = '1 1'
    aggregate_solid_volume_fraction_name = solid_volume_fraction
    skeleton_component_reference_accumulation_names = solid_reference_accumulation_for_biot
    constraint_jacobian_derivative_names = 'solid_local_material_mass_d_jacobian solid_mineral_eos_d_jacobian'
    constraint_state_derivative_names = 'solid_local_material_mass_d_intrinsic_density_ratio solid_local_material_mass_d_volume_fraction solid_mineral_eos_d_intrinsic_density_ratio solid_mineral_eos_d_volume_fraction'
    volume_fraction_state_derivative_names = 'implicit_state_zero implicit_state_one'
    reference_specific_volume = '${fparse 1/initial_solid_volume_fraction}'
    intrinsic_specific_volume_name = solid_intrinsic_specific_volume_from_constraints
    intrinsic_skeleton_density_name = solid_intrinsic_density_from_constraints
    constraint_norm_name = solid_biot_constraint_norm
  []
  [total_stress]
    type = ADReferenceSolidStressMaterial
    equivalent_pressure = p
    biot_coefficient_name = solid_biot_coefficient
  []
  [water_mass_storage]
    type = ADBiotPressureStorageMaterial
    pressure = p
    reference_density = ${water_density_kg_m3}
    fluid_bulk_modulus = ${water_bulk_modulus_pa}
    intrinsic_density_name = water_intrinsic_density
    reference_accumulation_name = water_reference_accumulation
    storage_rate_name = water_reference_storage_rate
  []
  [water_flux]
    type = ADBiotDarcyReferenceFluxMaterial
    pressure = p
    intrinsic_density_name = water_intrinsic_density
    permeability = ${water_permeability_m2}
    viscosity = ${water_viscosity_pa_s}
    reference_mobility_name = water_mobility_ref
    reference_mass_flux_name = water_reference_mass_flux
  []
  [biot_analytic_error]
    type = ADParsedMaterial
    material_property_names = 'solid_biot_coefficient solid_biot_implicit_diagnostic'
    property_name = biot_analytic_error
    expression = 'solid_biot_coefficient-solid_biot_implicit_diagnostic'
  []
  [biot_fixed_pressure_fd_error]
    type = ADParsedMaterial
    material_property_names = 'solid_biot_coefficient biot_fixed_pressure_fd_check'
    property_name = biot_fixed_pressure_fd_error
    expression = 'solid_biot_coefficient-biot_fixed_pressure_fd_check'
  []
  [solid_material_mass_constraint]
    type = ADParsedMaterial
    material_property_names = 'solid_reference_J solid_spatial_mass_ratio'
    property_name = solid_material_mass_constraint
    expression = 'solid_reference_J*solid_spatial_mass_ratio-1'
  []
[]

[Kernels]
  [solid_mass]
    type = ReviewSolidRate
    variable = density_field
    scale = 1
  []
  [solid_x]
    type = ReferenceMomentum
    variable = ux
    component = 0
  []
  [solid_y]
    type = ReferenceMomentum
    variable = uy
    component = 1
  []
  [water_storage]
    type = ReviewFluidBalance
    scale = 1
    conservative = false
    save_in = water_reaction
    variable = p
  []
[]

[AuxKernels]
  [biot_coefficient_output]
    type = ADMaterialRealAux
    variable = biot_coefficient_state
    property = solid_biot_coefficient
    execute_on = 'INITIAL TIMESTEP_END'
  []
  [solid_intrinsic_density_ratio_output]
    type = ADMaterialRealAux
    variable = solid_intrinsic_density_ratio_state
    property = solid_intrinsic_density_ratio
    execute_on = 'INITIAL TIMESTEP_END'
  []
  [solid_volume_fraction_output]
    type = ADMaterialRealAux
    variable = solid_volume_fraction_state
    property = solid_volume_fraction
    execute_on = 'INITIAL TIMESTEP_END'
  []
[]

[BCs]
  [symmetry_x]
    type = DirichletBC
    variable = ux
    boundary = left
    value = 0
  []
  [symmetry_y]
    type = DirichletBC
    variable = uy
    boundary = bottom
    value = 0
  []
  [rigid_top]
    type = FunctionDirichletBC
    variable = uy
    boundary = top
    function = top_displacement
  []
  [drained_side]
    type = DirichletBC
    variable = p
    boundary = right
    value = 0
  []
[]

[Postprocessors]
  [mass_error_max]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_material_mass_constraint
    value_type = max
  []
  [mass_error_min]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_material_mass_constraint
    value_type = min
  []
  [density_max]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_intrinsic_density_ratio
    value_type = max
  []
  [density_min]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_intrinsic_density_ratio
    value_type = min
  []
  [phi_max]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_volume_fraction
    value_type = max
  []
  [phi_min]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_volume_fraction
    value_type = min
  []
  [J_max]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_reference_J
    value_type = max
  []
  [J_min]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_reference_J
    value_type = min
  []
  [water_boundary_residual]
    execute_on = 'INITIAL TIMESTEP_END'
    type = NodalDofSum
    variable = water_reaction
    boundary = right
  []
  [outflow_reaction]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ParsedPostprocessor
    pp_names = water_boundary_residual
    expression = '-water_boundary_residual'
  []
  [water_mass]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementIntegralMaterialProperty
    mat_prop = water_reference_accumulation
  []
  [water_rate]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementIntegralMaterialProperty
    mat_prop = water_reference_storage_rate
  []
  [water_discrete_rate]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementIntegralMaterialProperty
    mat_prop = water_reference_discrete_storage_rate
  []
  [outflow]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADSideIntegralMaterialProperty
    property = water_reference_mass_flux
    component = 0
    boundary = right
  []
  [solid_mass_integral_error]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementIntegralMaterialProperty
    mat_prop = solid_material_mass_constraint
  []
  [pressure_x0]
    execute_on = 'INITIAL TIMESTEP_END'
    type = PointValue
    variable = p
    point = '0 0 0'
  []
  [pressure_x03]
    execute_on = 'INITIAL TIMESTEP_END'
    type = PointValue
    variable = p
    point = '0.3 0 0'
  []
  [pressure_x08]
    execute_on = 'INITIAL TIMESTEP_END'
    type = PointValue
    variable = p
    point = '0.8 0 0'
  []
  [side_displacement]
    execute_on = 'INITIAL TIMESTEP_END'
    type = PointValue
    variable = ux
    point = '1 0.1 0'
  []
  [top_displacement]
    execute_on = 'INITIAL TIMESTEP_END'
    type = PointValue
    variable = uy
    point = '1 0.1 0'
  []
  [vertical_nominal_stress]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADMaterialTensorAverage
    rank_two_tensor = reference_solid_total_first_piola
    index_i = 1
    index_j = 1
    use_displaced_mesh = false
  []
  [biot_average]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementAverageMaterialProperty
    mat_prop = solid_biot_coefficient
  []
  [biot_minimum]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_biot_coefficient
    value_type = min
  []
  [biot_maximum]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_biot_coefficient
    value_type = max
  []
  [biot_analytic_error_l2]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADMaterialScalarL2Error
    property = biot_analytic_error
    function = zero
  []
  [biot_fixed_pressure_fd_error_l2]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADMaterialScalarL2Error
    property = biot_fixed_pressure_fd_error
    function = zero
  []
  [solid_material_mass_constraint_l2]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADMaterialScalarL2Error
    property = solid_material_mass_constraint
    function = zero
  []
  [solid_mineral_eos_constraint_l2]
    execute_on = 'INITIAL TIMESTEP_END'
    type = ADMaterialScalarL2Error
    property = solid_mineral_eos_constraint
    function = zero
  []
[]

[Preconditioning]
  [monolithic]
    type = SMP
    full = true
    petsc_options_iname = '-pc_type -pc_factor_mat_solver_type'
    petsc_options_value = 'lu superlu_dist'
  []
[]

[Executioner]
  type = Transient
  solve_type = NEWTON
  automatic_scaling = true
  compute_scaling_once = false
  nl_abs_tol = 1e-10
  nl_rel_tol = 1e-11
  nl_max_its = 30
  start_time = 0
  end_time = 0.04
  dt = 0.01

[]

[Outputs]
  execute_on = 'INITIAL TIMESTEP_END'
  csv = true
  console = false
[]

[VectorPostprocessors]
  [pressure_line]
    type = LineValueSampler
    variable = p
    start_point = '0 0 0'
    end_point = '1 0 0'
    num_points = 41
    sort_by = x
    execute_on = TIMESTEP_END
  []
[]
