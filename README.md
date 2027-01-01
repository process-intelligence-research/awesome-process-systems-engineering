# Awesome Process Systems Engineering [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of awesome process systems engineering (PSE) software, tools and resources.

Process systems engineering is about modelling, optimizing, designing and operating chemical processes as systems. This list favours open-source tools. Commercial software is marked with 💲. Projects by the [Process Intelligence Research](https://www.pi-research.org/) group, which maintains this list, are marked with 🏠.

## Contents

- [Modelling and Simulation](#modelling-and-simulation)
  - [Flowsheeting](#flowsheeting)
  - [Thermodynamics and Properties](#thermodynamics-and-properties)
  - [Dynamic and Equation-Based Modelling](#dynamic-and-equation-based-modelling)
  - [Unit Operations](#unit-operations)
- [Optimization](#optimization)
  - [Modelling Languages](#modelling-languages)
  - [Solvers](#solvers)
    - [Linear, Quadratic and Mixed-Integer Linear](#linear-quadratic-and-mixed-integer-linear)
    - [Local Nonlinear](#local-nonlinear)
    - [Convex and Heuristic Mixed-Integer Nonlinear](#convex-and-heuristic-mixed-integer-nonlinear)
    - [Deterministic Global](#deterministic-global)
  - [Bayesian Optimization and Experimental Design](#bayesian-optimization-and-experimental-design)
- [Design and Synthesis](#design-and-synthesis)
  - [Heat Integration](#heat-integration)
  - [Superstructure Optimization](#superstructure-optimization)
  - [Reinforcement Learning for Synthesis](#reinforcement-learning-for-synthesis)
- [Operations](#operations)
  - [Control and Estimation](#control-and-estimation)
  - [Planning, Scheduling and Supply Chain](#planning-scheduling-and-supply-chain)
  - [Safety](#safety)
- [Data and AI](#data-and-ai)
  - [Hybrid Modelling and Surrogates](#hybrid-modelling-and-surrogates)
  - [Digitalization and Process Data](#digitalization-and-process-data)
  - [Standards and Interoperability](#standards-and-interoperability)
  - [Knowledge Graphs and Ontologies](#knowledge-graphs-and-ontologies)
  - [Generative AI and Agents](#generative-ai-and-agents)
- [Sustainability](#sustainability)
- [Education](#education)
  - [Courses](#courses)
  - [Books and Tutorials](#books-and-tutorials)
  - [Teaching Labs](#teaching-labs)
- [Resources](#resources)
  - [Datasets and Benchmarks](#datasets-and-benchmarks)
  - [Community](#community)
  - [Conferences](#conferences)
  - [Journals](#journals)
  - [Research Groups](#research-groups)
  - [Related Lists](#related-lists)

## Modelling and Simulation

### Flowsheeting

- [Aspen Plus](https://www.aspentech.com/products/engineering/aspen-plus) - 💲 Widely used commercial process simulator for chemicals.
- [BioSTEAM](https://github.com/BioSTEAMDevelopmentGroup/biosteam) - Design, simulation, techno-economic analysis and life cycle assessment of biorefineries in Python.
- [COCO](https://www.cocosimulator.org) - Free steady-state simulation environment built on the CAPE-OPEN standard.
- [DWSIM](https://github.com/DanWBR/dwsim11) - Steady-state and dynamic process simulator with a graphical interface.
- [H2Integrate](https://github.com/NREL/H2Integrate) - Design and techno-economic analysis of hybrid energy plants producing electricity, hydrogen, ammonia, steel and other products.
- [IDAES](https://github.com/IDAES/idaes-pse) - Equation-oriented framework for the design, analysis and optimization of process systems, built on Pyomo.
- [NeqSim](https://github.com/equinor/neqsim) - Java library for fluid properties and process simulation, with Python bindings.
- [OMChemSim](https://github.com/FOSSEE/OMChemSim) - Modelica library of chemical process models for steady-state flowsheets.
- [PrOMMiS](https://github.com/PrOMMiS/prommis) - Process optimization and modelling for minerals sustainability.
- [QSDsan](https://github.com/QSD-Group/QSDsan) - Quantitative sustainable design of sanitation and resource recovery systems.
- [TESPy](https://github.com/oemof/tespy) - Simulation of thermal engineering plants such as power plants and heat pumps.
- [WaterTAP](https://github.com/watertap-org/watertap) - Water treatment models and flowsheets, developed within the National Alliance for Water Innovation.

### Thermodynamics and Properties

- [Cantera](https://github.com/Cantera/cantera) - Chemical kinetics, thermodynamics and transport processes.
- [chemicals](https://github.com/CalebBell/chemicals) - Compilation of pure component chemical data and property correlations.
- [Clapeyron.jl](https://github.com/ClapeyronThermo/Clapeyron.jl) - Large library of thermodynamic models in Julia, and a framework for implementing your own.
- [CoolProp](https://github.com/CoolProp/CoolProp) - Thermophysical property database with wrappers for many languages.
- [FeOs](https://github.com/feos-org/feos) - Equations of state and classical density functional theory in Rust, with Python bindings.
- [Reaktoro](https://github.com/Reaktoro/reaktoro) - Modelling of chemically reactive systems.
- [RMG-Py](https://github.com/ReactionMechanismGenerator/RMG-Py) - Automatic generation of chemical reaction mechanisms, with thermodynamic and rate calculations.
- [teqp](https://github.com/usnistgov/teqp) - Equations of state from NIST, using automatic differentiation instead of hand-written derivatives.
- [thermo](https://github.com/CalebBell/thermo) - Chemical constants, property calculations and phase equilibria in Python.
- [ThermoPack](https://github.com/thermotools/thermopack) - Library of equations of state and phase equilibrium calculations.
- [ugropy](https://github.com/ipqa-research/ugropy) - Identification of functional groups for group contribution models such as UNIFAC.

### Dynamic and Equation-Based Modelling

- [DifferentialEquations.jl](https://github.com/SciML/DifferentialEquations.jl) - Suite of differential equation solvers in Julia.
- [gPROMS](https://www.siemens.com/en-gb/products/gproms/) - 💲 Commercial equation-oriented platform for advanced process modelling.
- [Modelica Standard Library](https://github.com/modelica/ModelicaStandardLibrary) - Free multi-domain component library, including thermal, fluid and control systems.
- [ModelingToolkit.jl](https://github.com/SciML/ModelingToolkit.jl) - Symbolic-numeric modelling framework in Julia.
- [OpenModelica](https://github.com/OpenModelica/OpenModelica) - Open-source Modelica modelling and simulation environment.
- [PyFMI](https://github.com/modelon-community/PyFMI) - Loading and simulating Functional Mock-up Units (FMUs) from Python.

### Unit Operations

- [CADET](https://github.com/cadet/CADET-Core) - Simulation of chromatography and other biochemical processes.
- [CADET-Process](https://github.com/fau-advanced-separations/CADET-Process) - Python interface for modelling and optimizing processes with CADET.
- [fluids](https://github.com/CalebBell/fluids) - Fluid dynamics for engineers, covering piping, fittings, pumps, tanks and compressible flow.
- [ht](https://github.com/CalebBell/ht) - Heat transfer correlations and calculations.

## Optimization

### Modelling Languages

- [CasADi](https://github.com/casadi/casadi) - Symbolic framework for nonlinear optimization and optimal control.
- [CVXPY](https://github.com/cvxpy/cvxpy) - Modelling language for convex optimization in Python.
- [DisjunctiveProgramming.jl](https://github.com/hdavid16/DisjunctiveProgramming.jl) - Generalized disjunctive programming extension to JuMP.
- [GAMSPy](https://github.com/GAMS-dev/gamspy) - 💲 Python interface to the GAMS modelling system.
- [GEKKO](https://github.com/BYU-PRISM/GEKKO) - Optimization and machine learning for time series and differential-algebraic systems.
- [InfiniteOpt.jl](https://github.com/infiniteopt/InfiniteOpt.jl) - JuMP extension for infinite-dimensional problems such as dynamic and stochastic optimization.
- [JuMP](https://github.com/jump-dev/JuMP.jl) - Mathematical optimization modelling language embedded in Julia.
- [Plasmo.jl](https://github.com/plasmo-dev/Plasmo.jl) - Graph-based modelling of structured optimization problems in Julia.
- [Pyomo](https://github.com/Pyomo/pyomo) - Optimization modelling in Python, including disjunctive and dynamic extensions.

### Solvers

#### Linear, Quadratic and Mixed-Integer Linear

- [Cbc](https://github.com/coin-or/Cbc) - Mixed-integer linear programming solver.
- [Gurobi](https://www.gurobi.com/products) - 💲 Commercial solver for linear, quadratic and mixed-integer programs.
- [HiGHS](https://github.com/ERGO-Code/HiGHS) - High-performance linear, quadratic and mixed-integer programming solver.
- [OSQP](https://github.com/osqp/osqp) - Operator splitting solver for convex quadratic programs.

#### Local Nonlinear

- [Ipopt](https://github.com/coin-or/Ipopt) - Interior point solver for large-scale nonlinear optimization.
- [POUNCE](https://github.com/jkitchin/pounce) - Interior point solver in pure Rust by John Kitchin, which began as a port of Ipopt, with a Pyomo interface.
- [Uno](https://github.com/cvanaret/Uno) - C++ framework unifying methods for nonlinearly constrained optimization, such as SQP and interior point.

#### Convex and Heuristic Mixed-Integer Nonlinear

- [Bonmin](https://github.com/coin-or/Bonmin) - Solver for convex MINLPs.
- [Juniper.jl](https://github.com/lanl-ansi/Juniper.jl) - Heuristic solver for mixed-integer nonlinear programs.
- [SHOT](https://github.com/coin-or/SHOT) - Supporting hyperplane solver, global for convex MINLPs and mainly heuristic for non-convex ones.

#### Deterministic Global

- [Alpine.jl](https://github.com/lanl-ansi/Alpine.jl) - Global solver for non-convex MINLPs based on adaptive piecewise convexification.
- [BARON](https://minlp.com/baron-solver) - 💲 Commercial global solver for nonlinear and mixed-integer nonlinear programs.
- [Couenne](https://github.com/coin-or/Couenne) - Global solver for non-convex MINLPs.
- [discopt](https://github.com/jkitchin/discopt) - MINLP solver by John Kitchin, using spatial branch and bound on a Rust core with a Python interface (alpha).
- [EAGO.jl](https://github.com/PSORLab/EAGO.jl) - Robust and global optimization in Julia.
- [MAiNGO](https://git.rwth-aachen.de/avt-svt/public/maingo) - McCormick-based deterministic global solver for MINLPs, with a [Python package](https://pypi.org/project/maingopy/).
- [SCIP](https://github.com/scipopt/scip) - Global solver for mixed-integer linear and nonlinear programs, with a [Python interface](https://github.com/scipopt/PySCIPOpt).

### Bayesian Optimization and Experimental Design

- [Ax](https://github.com/facebook/Ax) - Platform for adaptive experimentation.
- [BayBE](https://github.com/emdgroup/baybe) - Bayesian optimization and design of experiments, for example for reaction conditions and mixtures.
- [BoFire](https://github.com/experimental-design/bofire) - Experimental design and Bayesian optimization for real experiments.
- [BoTorch](https://github.com/pytorch/botorch) - Bayesian optimization library built on PyTorch.
- [ENTMOOT](https://github.com/cog-imperial/entmoot) - Bayesian optimization with tree-based surrogate models.
- [Summit](https://github.com/sustainable-processes/summit) - Machine learning tools for optimizing chemical reactions.

## Design and Synthesis

### Heat Integration

- [hensmith](https://github.com/BioSTEAMDevelopmentGroup/hensmith) - Automated heat exchanger network synthesis, from the BioSTEAM developers.
- [OpenPinch](https://github.com/waikato-ahuora-smart-energy-systems/OpenPinch) - Pinch analysis and total site integration toolkit.

### Superstructure Optimization

- [FOQUS](https://github.com/CCSI-Toolset/foqus) - Optimization, uncertainty quantification and surrogate modelling around process simulations.
- [GDPlib](https://github.com/SECQUOIA/gdplib) - Library of generalized disjunctive programming models for examples and benchmarking.

### Reinforcement Learning for Synthesis

- [Distillation Gym](https://github.com/lollcat/DistillationTrain-Gym) - Designing distillation trains with reinforcement learning and the COCO simulator.
- [DRL4ProcSyn](https://github.com/grimmlab/drl4procsyn) - AlphaZero-style flowsheet synthesis for separating azeotropic mixtures.
- [RL-Process-Design](https://github.com/lollcat/RL-Process-Design) - Early thesis project on reinforcement learning for process synthesis.

## Operations

### Control and Estimation

- [acados](https://github.com/acados/acados) - Fast embedded solvers for nonlinear optimal control.
- [do-mpc](https://github.com/do-mpc/do-mpc) - Robust model predictive control and moving horizon estimation in Python.
- [HILO-MPC](https://github.com/HILO-MPC/HILO-MPC) - Machine-learning-supported optimal control and estimation.
- [ModelPredictiveControl.jl](https://github.com/JuliaControl/ModelPredictiveControl.jl) - Model predictive control and moving horizon estimation in Julia.
- [PC-Gym](https://github.com/MaximilianB2/pc-gym) - Reinforcement learning environments for process control.
- [Python Control](https://github.com/python-control/python-control) - Analysis and design of feedback control systems.
- [SIPPY](https://github.com/CPCLAB-UNIPI/SIPPY) - System identification of linear dynamic models from input-output data.
- [SysIdentPy](https://github.com/wilsonrljr/sysidentpy) - Nonlinear system identification with NARMAX models.

### Planning, Scheduling and Supply Chain

- [OR-Gym](https://github.com/hubbs5/or-gym) - Reinforcement learning environments for operations research problems.
- [OR-Tools](https://github.com/google/or-tools) - Google's suite for combinatorial optimization, including constraint programming for scheduling.
- [PARETO](https://github.com/project-pareto/project-pareto) - Optimization framework for produced water management and beneficial reuse.
- [PyJobShop](https://github.com/PyJobShop/PyJobShop) - Production scheduling with constraint programming in Python.
- [STN Scheduler](https://github.com/jckantor/STN-Scheduler) - Scheduling of multipurpose batch processes with state-task networks.

### Safety

- [Chama](https://github.com/sandialabs/chama) - Optimization of sensor placement for monitoring programmes.
- [HyRAM+](https://github.com/sandialabs/hyram) - Risk assessment models for hydrogen and other alternative fuels.
- [preHAZOP](https://github.com/TUDoAD/preHAZOP) - Automated early-stage safety assessment from DEXPI P&IDs and DWSIM simulation exports.

## Data and AI

### Hybrid Modelling and Surrogates

- [DeepXDE](https://github.com/lululxvi/deepxde) - Scientific machine learning and physics-informed neural networks.
- [DiffEqFlux.jl](https://github.com/SciML/DiffEqFlux.jl) - Neural differential equations in Julia.
- [ENFORCE](https://github.com/process-intelligence-research/ENFORCE) - 🏠 Neural networks with nonlinear constraints, enforced by adaptive-depth projection.
- [Gurobi Machine Learning](https://github.com/Gurobi/gurobi-machinelearning) - Embedding trained machine learning models in Gurobi optimization models.
- [KAN optimization](https://github.com/process-intelligence-research/optimization-over-KANs) - 🏠 Deterministic global optimization over trained Kolmogorov-Arnold networks.
- [NeuralOperator](https://github.com/neuraloperator/neuraloperator) - Neural operators for learning mappings between function spaces.
- [NeuralPDE.jl](https://github.com/SciML/NeuralPDE.jl) - Physics-informed neural network solvers for partial differential equations.
- [NeuroMANCER](https://github.com/pnnl/neuromancer) - Differentiable programming for constrained optimization, system identification and control.
- [OMLT](https://github.com/cog-imperial/OMLT) - Embedding neural networks and gradient-boosted trees in Pyomo models.
- [PhysicsNeMo](https://github.com/NVIDIA/physicsnemo) - NVIDIA framework for training physics-based machine learning models.
- [PySINDy](https://github.com/dynamicslab/pysindy) - Sparse identification of nonlinear dynamical systems.
- [PySR](https://github.com/MilesCranmer/PySR) - Symbolic regression in Python and Julia.
- [reluMIP](https://github.com/process-intelligence-research/ReLU_ANN_MILP) - 🏠 Embedding ReLU neural networks in mixed-integer programs.
- [SMT](https://github.com/SMTorg/smt) - Surrogate Modeling Toolbox in Python.

### Digitalization and Process Data

- [BibMon](https://github.com/petrobras/BibMon) - Process monitoring, fault detection and soft sensing in Python, from Petrobras.
- [DEXPI Studio](https://github.com/process-intelligence-research/DEXPI-Studio) - 🏠 Desktop interface for exploring DEXPI P&ID models.
- [DEXPI2graphML](https://github.com/TUDoAD/DEXPI2graphML) - Conversion of DEXPI P&IDs into graphs for machine learning.
- [opcua-asyncio](https://github.com/FreeOpcUa/opcua-asyncio) - OPC UA client and server for Python.
- [plant-formats](https://github.com/ChemE-as-Code/plant-formats) - 🏠 Shared, standards-based file formats for chemical plants written as code (alpha).
- [pyDEXPI](https://github.com/process-intelligence-research/pyDEXPI) - 🏠 Toolkit for process flow and piping and instrumentation diagrams in the DEXPI standard.
- [SFILES 2.0](https://github.com/process-intelligence-research/SFILES2) - 🏠 Text-based representation of process flow diagrams and P&IDs.

### Standards and Interoperability

- [CAPE-OPEN](https://www.colan.org) - Interface standards for connecting process simulation software, maintained by CO-LaN.
- [CFIHOS](https://www.iogp.org/blog/standards/new-initiative-will-ease-information-handover/) - Standard for information handover in capital facility projects, hosted by IOGP.
- [DEXPI](https://dexpi.org) - Data exchange standard for the process industry, focused on piping and instrumentation diagrams.
- [FMI](https://github.com/modelica/fmi-standard) - Functional Mock-up Interface, a free standard for exchanging dynamic models between tools.
- [MTP](https://vdi.de/en/home/vdi-standards/details/vdivdenamur-2658-blatt-1-automation-engineering-of-modular-systems-in-the-process-industry-general-concept-and-interfaces) - Module Type Package for the automation of modular plants, defined in VDI/VDE/NAMUR 2658.
- [OPC UA](https://opcfoundation.org/developer-tools/specifications-unified-architecture) - Communication standard for industrial data, with a [companion specification for DEXPI](https://opcfoundation.org/markets-collaboration/dexpi/).

### Knowledge Graphs and Ontologies

- [OntoCAPE](https://www.springer.com/us/book/9783642046544) - Book on the ontology for computer-aided process engineering.
- [The World Avatar](https://github.com/TheWorldAvatar/stack) - Knowledge-graph-based digital twin project, started at the University of Cambridge.

### Generative AI and Agents

- [AI-PFD-Generator](https://github.com/ScottDuncanAI/AI-PFD-Generator) - Claude skill that turns a process description into an editable process flow diagram.
- [ChemE-as-Code](https://github.com/ChemE-as-Code/core) - 🏠 Chemical plant designs as plain files in git, edited by engineers and AI agents and checked by tools.
- [Context is all you need](https://arxiv.org/abs/2603.12813) - Paper on multi-agent AI that generates flowsheet simulation models.
- [PID-to-Knowledge-Graph](https://github.com/ScottDuncanAI/PID-to-Knowledge-Graph) - Claude skill that turns P&ID drawings into a process knowledge graph.
- [Sketch2Simulation](https://github.com/OptiMaL-PSE-Lab/Sketch2Simulation) - Multi-agent pipeline that turns process sketches into Aspen HYSYS simulations (requires a HYSYS licence).

## Sustainability

- [Activity Browser](https://github.com/LCA-ActivityBrowser/activity-browser) - Graphical interface for life cycle assessment with Brightway.
- [Brightway](https://github.com/brightway-lca/brightway25) - Life cycle assessment framework in Python.
- [openLCA](https://github.com/GreenDelta/olca-app) - Open-source life cycle assessment desktop application.
- [premise](https://github.com/polca/premise) - Prospective life cycle assessment, coupling ecoinvent with integrated assessment models.
- [PULPO](https://github.com/flechtenberg/pulpo) - Life cycle optimization based on life cycle inventories.

## Education

### Courses

- [AI in (Bio)Chemical Engineering](https://github.com/process-intelligence-research/AI-in-Bio-Chemical-Engineering-Lecture-Coding) - 🏠 Python examples from the lecture.
- [Chemical Process Control](https://github.com/jckantor/CBE30338) - Jupyter notebooks for CBE 30338 at the University of Notre Dame.
- [Computational Practicum](https://github.com/process-intelligence-research/computational_practicum_lecture_coding) - 🏠 Python examples from the lecture.
- [Introduction to Chemical Engineering Analysis](https://github.com/jckantor/CBE20255) - Jupyter notebooks on mass and energy balances for CBE 20255 at the University of Notre Dame.
- [Machine Learning in Chemical Engineering](https://github.com/edgarsmdn/MLCE_book) - Hands-on course material from groups in Magdeburg and at Imperial College London.
- [Process Dynamics and Control in Python](https://apmonitor.com/pdc/index.php/Main/CourseSyllabus) - Course at Brigham Young University, with [source code](https://github.com/APMonitor/pdc).
- [Process Operations](https://github.com/jckantor/CBE40455) - Jupyter notebooks for CBE 40455 at the University of Notre Dame.

### Books and Tutorials

- [Hands-On Mathematical Optimization with Python](https://github.com/mobook/MO-book) - Companion notebooks to the book.
- [ND Pyomo Cookbook](https://github.com/jckantor/ND-Pyomo-Cookbook) - Notebooks on solving modelling and optimization problems with Pyomo.
- [Pyomo Tutorials](https://github.com/Pyomo/pyomo-tutorials) - Up-to-date tutorials from the Pyomo developers.

### Teaching Labs

- [CAChemE Learn](https://github.com/CAChemE/learn) - Interactive notebooks with simulations for chemical and process engineering courses.
- [TCLab](https://github.com/jckantor/TCLab) - Python interface to the Arduino-based Temperature Control Lab.

## Resources

### Datasets and Benchmarks

- [New TEP Datasets](https://github.com/anasouzac/new_tep_datasets) - Continuous Tennessee Eastman simulations with randomly chosen faults.
- [Open Reaction Database](https://github.com/open-reaction-database/ord-data) - Open data on chemical reactions, with a [structured schema](https://github.com/open-reaction-database/ord-schema).
- [PID2Graph](https://zenodo.org/records/14803338) - Benchmark dataset for P&ID digitization with graph-level ground truth, from [this paper](https://arxiv.org/abs/2411.13929).
- [Process Atlas](https://github.com/ChemE-as-Code/process-library) - 🏠 Library of AI-generated, concept-stage process designs with life cycle inventories. Not independently reviewed.
- [Pyomo MINLP Benchmarking](https://github.com/grossmann-group/pyomo-MINLP-benchmarking) - MINLPLib problems converted to Pyomo, with benchmark scripts.
- [Tennessee Eastman Challenge Archive](https://github.com/camaramm/tennessee-eastman-challenge) - Archive of the classic plant-wide control and fault detection problem.
- [Tennessee Eastman Simulation Codes](https://github.com/camaramm/tennessee-eastman-profBraatz) - Fortran codes for open-loop and closed-loop simulation, from the Braatz group.

### Community

- [CACHE](https://cache.org/) - Non-profit supporting computing in chemical engineering education.
- [CAPE Working Party](https://cape-wp.com/) - Working party of the European Federation of Chemical Engineering on computer-aided process engineering, which runs the ESCAPE and CAPE Forum conferences and awards prizes.
- [PSE Community](https://psecommunity.org) - Conferences, jobs, teaching material and LAPSE, the open archive for process systems engineering.

### Conferences

Dates were last checked in January 2027. Please confirm them on the conference website before planning a trip.

| Conference | Focus | Held | Next edition |
| --- | --- | --- | --- |
| [ADCHEM](https://www.adchem2027.org/) | Advanced control of chemical processes (IFAC symposium) | Every 3 years | 13–16 July 2027, Hong Kong |
| [AIChE Annual Meeting](https://www.aiche.org/conferences/aiche-annual-meeting) | All of chemical engineering, including computing and systems technology | Yearly | 31 October – 4 November 2027, San Diego, USA |
| [CAPE Forum](https://cape-wp.com/events/cape_forum_series/) | Small, discussion-focused meeting on computer-aided process engineering | Yearly | To be announced (last: 2026, Salamanca, Spain) |
| [DYCOPS](https://www.dycops2025.org/) | Dynamics and control of process systems, including biosystems (IFAC symposium) | Every 3 years | 20–24 August 2028, Guanajuato, Mexico |
| [ECCE](https://www.ecce-ecab2027.org/) | All of chemical engineering, held jointly with the biotechnology congress ECAB | Every 2 years | 13–16 September 2027, Edinburgh, UK |
| [ESCAPE](https://www.escape37.com/) | Computer-aided process engineering, the main European PSE conference | Yearly | 7–10 June 2027, Trondheim, Norway |
| [FOCAPD](https://focapd.cache.org/) | Foundations of computer-aided process design | Every 5 years | To be announced (last: 2024, Breckenridge, USA) |
| [FOCAPO/CPC](https://focapo-cpc.cache.org/) | Foundations of process operations and chemical process control | Every 5 years | 10–14 January 2027, Tucson, USA |
| [FOPAM](https://fopam.cache.org/) | Foundations of process analytics and machine learning | Every 3 years | To be announced (last: 2026, Decatur, USA) |
| [IFAC World Congress](https://ifac-control.org/conferences/24th-ifac-world-congress/) | All of automatic control, including process control | Every 3 years | 8–13 July 2029, Amsterdam, Netherlands |
| [PSE](https://psecommunity.org/pse-2027-abstract-deadline-oct-2) | Process systems engineering, the main international conference of the field | Every 3 years | 20–23 June 2027, Puerto Vallarta, Mexico |
| [PSE Asia](https://pseasia2026.org/) | Process systems engineering in Asia | Every 2 years | To be announced (last: 2026, Seoul, South Korea) |

### Journals

"Full" means that every article is open access. "Optional" means that authors can choose it, usually for a fee.

| Journal | Publisher | Focus | Open access |
| --- | --- | --- | --- |
| [ACS Sustainable Chemistry & Engineering](https://pubs.acs.org/journal/ascecg) | ACS | Green chemistry and sustainable processes | Optional |
| [AIChE Journal](https://aiche.onlinelibrary.wiley.com/journal/15475905) | Wiley | All of chemical engineering, with a PSE section | Optional |
| [Chemical Engineering Research and Design](https://www.sciencedirect.com/journal/chemical-engineering-research-and-design) | Elsevier, for IChemE | All of chemical engineering, including process design | Optional |
| [Chemical Engineering Science](https://www.sciencedirect.com/journal/chemical-engineering-science) | Elsevier | Fundamentals of chemical engineering, including modelling | Optional |
| [Computers & Chemical Engineering](https://www.sciencedirect.com/journal/computers-and-chemical-engineering) | Elsevier | The core PSE journal, covering computing and systems technology | Optional |
| [Control Engineering Practice](https://www.sciencedirect.com/journal/control-engineering-practice) | Elsevier, for IFAC | Applied control, including process control | Optional |
| [Digital Chemical Engineering](https://www.sciencedirect.com/journal/digital-chemical-engineering) | Elsevier, for IChemE | Digitalization, machine learning and digital twins | Full |
| [IFAC-PapersOnLine](https://www.sciencedirect.com/journal/ifac-papersonline) | Elsevier, for IFAC | Proceedings of IFAC conferences such as ADCHEM and DYCOPS | Full |
| [Industrial & Engineering Chemistry Research](https://pubs.acs.org/journal/iecred) | ACS | Applied chemistry and chemical engineering, with a PSE section | Optional |
| [Journal of Global Optimization](https://link.springer.com/journal/10898) | Springer | Theory and algorithms of global optimization | Optional |
| [Journal of Process Control](https://www.sciencedirect.com/journal/journal-of-process-control) | Elsevier, for IFAC | Control, monitoring and operation of processes | Optional |
| [Optimization and Engineering](https://link.springer.com/journal/11081) | Springer | Optimization methods for engineering problems | Optional |
| [Process Safety and Environmental Protection](https://www.sciencedirect.com/journal/process-safety-and-environmental-protection) | Elsevier, for IChemE | Process safety and environmental engineering | Optional |
| [Systems & Control Transactions](https://psecommunity.org/sct) | PSE Press | Proceedings of PSE conferences such as ESCAPE and FOCAPD | Full |

### Research Groups

- [PSE Research Groups](GROUPS.md) - Academic groups by country, with topics, GitHub organisations and an [interactive map](data/groups.geojson). Additions are welcome.

### Related Lists

- [Awesome Chemical Engineering Education](https://github.com/kevingreenman/awesome-chemical-engineering-education) - Online chemical engineering education resources.
- [Awesome Cheminformatics](https://github.com/hsiaoyi0504/awesome-cheminformatics) - Cheminformatics software and resources.
- [Awesome Optimization](https://github.com/ebrahimpichka/awesome-optimization) - Courses and educational resources for mathematical optimization.
- [Awesome Python Chemistry](https://github.com/lmmentel/awesome-python-chemistry) - Python packages related to chemistry.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first.
