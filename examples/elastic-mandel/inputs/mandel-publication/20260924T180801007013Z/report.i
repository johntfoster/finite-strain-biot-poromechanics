# Water-filled Mandel consolidation on the solid reference configuration.
# The quarter-domain uses Q2 displacement and continuous Q1 pore pressure.
# Solid partial density is eliminated by exact solid conservation; mineral state and Biot coefficient are local outputs.

mesh_nx := 20
mesh_ny := 2
stiffness_scale_pa := 1e9
initial_solid_volume_fraction := 0.9
skeleton_bulk_modulus_pa := '${fparse 1.0*stiffness_scale_pa}'
skeleton_shear_modulus_pa := '${fparse 0.75*stiffness_scale_pa}'
mineral_bulk_modulus_pa := '${fparse 2.5*stiffness_scale_pa}'
water_bulk_modulus_pa := '${fparse 8.0*stiffness_scale_pa}'
water_density_kg_m3 := 1000
water_viscosity_pa_s := 1e-3
water_permeability_m2 := '${fparse 1.5*water_viscosity_pa_s/stiffness_scale_pa}'
time_sequence := '0 0.001 0.002 0.003 0.004 0.005 0.006 0.007 0.008 0.009 0.01 0.011 0.012 0.013 0.014 0.015 0.016 0.017 0.018 0.019 0.02 0.022 0.024 0.026 0.028 0.03 0.032 0.034 0.036 0.038 0.04 0.042 0.044 0.046 0.05 0.054 0.058 0.062 0.066 0.07 0.074 0.078 0.082 0.086 0.09 0.094 0.102 0.11 0.118 0.126 0.134 0.142 0.15 0.158 0.166 0.174 0.182 0.19 0.198 0.206 0.222 0.238 0.254 0.27 0.286 0.302 0.318 0.334 0.35 0.366 0.382 0.398 0.414 0.43 0.446 0.462 0.478 0.494 0.51 0.526 0.542 0.558 0.574 0.59 0.606 0.622 0.638 0.654 0.67 0.686 0.702'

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
    type = PiecewiseLinear
    x = '0 0.001 0.002 0.003 0.004 0.005 0.006 0.007 0.008 0.009 0.01 0.011 0.012 0.013 0.014 0.015 0.016 0.017 0.018 0.019 0.02 0.022 0.024 0.026 0.028 0.03 0.032 0.034 0.036 0.038 0.04 0.042 0.044 0.046 0.05 0.054 0.058 0.062 0.066 0.07 0.074 0.078 0.082 0.086 0.09 0.094 0.102 0.11 0.118 0.126 0.134 0.142 0.15 0.158 0.166 0.174 0.182 0.19 0.198 0.206 0.222 0.238 0.254 0.27 0.286 0.302 0.318 0.334 0.35 0.366 0.382 0.398 0.414 0.43 0.446 0.462 0.478 0.494 0.51 0.526 0.542 0.558 0.574 0.59 0.606 0.622 0.638 0.654 0.67 0.686 0.702'
    y = '-4.197718157019555e-06 -4.246196353808046e-06 -4.273026866741537e-06 -4.293798793686158e-06 -4.311433388149417e-06 -4.3270638278003e-06 -4.341271208392556e-06 -4.354400685537402e-06 -4.366677120144292e-06 -4.378256682444213e-06 -4.389253065478035e-06 -4.399752088106224e-06 -4.409820415137876e-06 -4.419511055311167e-06 -4.428866982794119e-06 -4.437923610185395e-06 -4.446710529025672e-06 -4.455252766635065e-06 -4.463571713940551e-06 -4.471685823668552e-06 -4.479611144620565e-06 -4.494949996986197e-06 -4.509682309329768e-06 -4.523882712968329e-06 -4.537611509030199e-06 -4.550918127350372e-06 -4.563843560656344e-06 -4.576422128321328e-06 -4.588682788499207e-06 -4.600650137593838e-06 -4.612345187484505e-06 -4.623785980719699e-06 -4.634988084703283e-06 -4.645964993483893e-06 -4.667288756798887e-06 -4.687834950808028e-06 -4.70766414487655e-06 -4.726824560667363e-06 -4.745355448487325e-06 -4.763289495414028e-06 -4.780654549393507e-06 -4.797474856837975e-06 -4.813771952900284e-06 -4.82956530324888e-06 -4.844872767818397e-06 -4.859710936915529e-06 -4.88804080317284e-06 -4.914670022968591e-06 -4.939703643624794e-06 -4.963238792215143e-06 -4.985365946232077e-06 -5.006169740809108e-06 -5.025729528549762e-06 -5.044119803547532e-06 -5.061410547460915e-06 -5.077667527868502e-06 -5.092952564895579e-06 -5.107323774761339e-06 -5.120835795096632e-06 -5.133539994905494e-06 -5.156715232223253e-06 -5.177202232487959e-06 -5.195312821552201e-06 -5.211322653963555e-06 -5.22547540923857e-06 -5.23798650098385e-06 -5.249046355667667e-06 -5.258823311039043e-06 -5.267466178334302e-06 -5.275106507275855e-06 -5.281860588339593e-06 -5.287831222767056e-06 -5.293109287263176e-06 -5.29777511719526e-06 -5.301899729346389e-06 -5.305545902834252e-06 -5.308769134647685e-06 -5.311618484344761e-06 -5.314137320769243e-06 -5.316363982150895e-06 -5.318332359636764e-06 -5.320072413135157e-06 -5.321610627323748e-06 -5.322970414762564e-06 -5.324172472247455e-06 -5.325235095827977e-06 -5.326174459284446e-06 -5.327004860302759e-06 -5.327738938093912e-06 -5.328387865770518e-06 -5.328961520408406e-06'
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
    type = ADBinarySolidSpatialMassMaterial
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
    type = ReferenceFluidMass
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
  [pressure_x0]
    type = PointValue
    variable = p
    point = '0 0 0'
  []
  [pressure_x03]
    type = PointValue
    variable = p
    point = '0.3 0 0'
  []
  [pressure_x08]
    type = PointValue
    variable = p
    point = '0.8 0 0'
  []
  [side_displacement]
    type = PointValue
    variable = ux
    point = '1 0.1 0'
  []
  [top_displacement]
    type = PointValue
    variable = uy
    point = '1 0.1 0'
  []
  [vertical_nominal_stress]
    type = ADMaterialTensorAverage
    rank_two_tensor = reference_solid_total_first_piola
    index_i = 1
    index_j = 1
    use_displaced_mesh = false
  []
  [biot_average]
    type = ADElementAverageMaterialProperty
    mat_prop = solid_biot_coefficient
  []
  [biot_minimum]
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_biot_coefficient
    value_type = min
  []
  [biot_maximum]
    type = ADElementExtremeMaterialProperty
    mat_prop = solid_biot_coefficient
    value_type = max
  []
  [biot_analytic_error_l2]
    type = ADMaterialScalarL2Error
    property = biot_analytic_error
    function = zero
  []
  [biot_fixed_pressure_fd_error_l2]
    type = ADMaterialScalarL2Error
    property = biot_fixed_pressure_fd_error
    function = zero
  []
  [solid_material_mass_constraint_l2]
    type = ADMaterialScalarL2Error
    property = solid_material_mass_constraint
    function = zero
  []
  [solid_mineral_eos_constraint_l2]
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
  nl_abs_tol = 1e-7
  nl_rel_tol = 1e-9
  nl_max_its = 30
  start_time = 0
  end_time = 0.702
  [TimeStepper]
    type = TimeSequenceStepper
    time_sequence = ${time_sequence}
  []
[]

[Outputs]
  execute_on = TIMESTEP_END
  csv = true
  console = false
[]

[VectorPostprocessors]
  [pressure_profile]
    type = LineValueSampler
    variable = p
    start_point = '0 0.05 0'
    end_point = '1 0.05 0'
    num_points = 81
    sort_by = x
    execute_on = TIMESTEP_END
  []
  [ux_profile]
    type = LineValueSampler
    variable = ux
    start_point = '0 0.05 0'
    end_point = '1 0.05 0'
    num_points = 21
    sort_by = x
    execute_on = TIMESTEP_END
  []
  [uy_profile]
    type = LineValueSampler
    variable = uy
    start_point = '1 0 0'
    end_point = '1 0.1 0'
    num_points = 9
    sort_by = y
    execute_on = TIMESTEP_END
  []
[]
