# Datasets and Benchmarks for Process Systems Engineering

Openly accessible data and test problems, sorted by topic. Licences are quoted from the source; please read them there before use. Entries marked with 🏠 come from the group that maintains this list. The list is incomplete and has no ranking.

**Add or correct an entry:** [fill in the form](../../issues/new?template=list-entry.yml), or edit [data/datasets.csv](data/datasets.csv) in a pull request. This page is generated from that file, so please do not edit it by hand.

"Checked" is the day the entry was last compared with its official page; it is empty if that has not been done yet.

49 entries.

- [Process monitoring and fault detection](#process-monitoring-and-fault-detection)
- [Flowsheets and P&IDs](#flowsheets-and-pids)
- [Thermophysical properties](#thermophysical-properties)
- [Reactions and kinetics](#reactions-and-kinetics)
- [Optimization test problems](#optimization-test-problems)
- [Control benchmarks](#control-benchmarks)
- [Planning and scheduling](#planning-and-scheduling)
- [Energy and sustainability](#energy-and-sustainability)
- [Bioprocesses](#bioprocesses)
- [Language models and agents](#language-models-and-agents)

## Process monitoring and fault detection

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [3W Dataset](https://github.com/petrobras/3W) | Labelled time series of normal operation and undesirable events in offshore oil wells, published by Petrobras. | 2,228 instances, 10 classes (version 2.0.0) | Parquet | CC BY 4.0 (data) | 2022 | [DOI](https://doi.org/10.1038/s41597-026-07225-z) | 2027-01-01 |
| [Additional Tennessee Eastman Process Simulation Data](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/6C3JR1) | Simulated Tennessee Eastman process runs, fault-free and with 20 fault types, split into training and testing sets. | 500 runs per fault type, 52 process variables | RData | public domain dedication (custom terms) | 2017 | [DOI](https://doi.org/10.7910/DVN/6C3JR1) |  |
| [Batch Distillation Data for Anomaly Detection](https://zenodo.org/records/25055495) | Laboratory batch distillation runs, fault-free and anomalous, with sensor, NMR, image and audio data plus simulations. | 119 experiments, 115 with simulations | ZIP archives, CSV, YAML | CC BY 4.0 | 2025 | [DOI](https://doi.org/10.5281/zenodo.17395543) | 2027-01-01 |
| [Continuous distillation anomaly data (TUM)](https://zenodo.org/records/17628963) | Time series from a continuous distillation mini-plant under normal and anomalous operation in three process scenarios. | 28 experiments, 630 h | ZIP archive | CC BY 4.0 | 2025 | [DOI](https://doi.org/10.5281/zenodo.17628963) | 2027-01-01 |
| [New TEP Datasets](https://github.com/anasouzac/new_tep_datasets) | Continuous Tennessee Eastman simulations with randomly chosen faults and durations, from two different simulators. | 1 or 3 years of operation per file, 54 columns | CSV | not stated | 2021 |  | 2027-01-01 |
| [PRONTO heterogeneous benchmark dataset](https://zenodo.org/records/1341583) | Process measurements, alarms, high-frequency signals, operation log and videos from an industrial-scale multiphase flow facility with induced faults. | 1.7 GB archive | ZIP archive | CC BY 4.0 | 2019 | [DOI](https://doi.org/10.5281/zenodo.1341583) | 2027-01-01 |
| [Tennessee Eastman Reference Data (DTU)](https://data.dtu.dk/articles/dataset/Tennessee_Eastman_Reference_Data_for_Fault-Detection_and_Decision_Support_Systems/13385936) | Extended Tennessee Eastman simulations with process faults, setpoint changes and mode transitions across six operating modes. | 28 faults, 6 modes, 500 runs per fault, 100 h each | HDF5 | CC0 | 2021 | [DOI](https://doi.org/10.11583/DTU.13385936) | 2027-01-01 |
| [Tennessee Eastman Simulation Codes](https://github.com/camaramm/tennessee-eastman-profBraatz) | Fortran codes for open-loop and closed-loop simulation, with training and testing data, from the Braatz group. |  | Fortran 77, data files | custom terms (see README) | 2017 |  | 2027-01-01 |

## Flowsheets and P&IDs

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [FOSSEE DWSIM completed flowsheets](https://dwsim.fossee.in/flowsheeting-project/completed-flowsheet) | Process flowsheets rebuilt in the open-source simulator DWSIM by students and practitioners, with documentation. | 275 flowsheets | DWSIM files | CC BY-SA 4.0 | 2026 |  | 2027-01-01 |
| [PID2Graph](https://zenodo.org/records/14803338) | P&ID images paired with graphs of their symbols and connections, as complete plans and patches. | 9.3 GB | GraphML, images | CC BY-SA 4.0 | 2025 | [DOI](https://doi.org/10.5281/zenodo.14803338) | 2027-01-01 |
| [PIDQA](https://github.com/mgupta70/PIDQA) | Question-answer pairs about the 500 sheets of Dataset-P&ID, each with a Cypher query. | 64,000 pairs, 500 P&ID sheets | not stated | CC0-1.0 | 2025 |  | 2027-01-01 |
| [Process Atlas](https://github.com/ChemE-as-Code/process-library) | 🏠 AI-generated, not independently reviewed chemical process designs as text files, with flowsheets and life cycle inventories. | more than 300 processes | YAML, DEXPI | CC BY 4.0 (data) | 2026 |  | 2027-01-01 |
| [Synthetic SFILES for control structure generation](https://zenodo.org/records/7658798) | 🏠 Synthetically generated flowsheets as SFILES strings for predicting control structures from process flow diagrams. | training, test and augmented sets, 25 MB | JSON | CC BY 4.0 | 2023 | [DOI](https://doi.org/10.5281/zenodo.7658798) | 2027-01-01 |
| [UNRAVEL petrochemical process models](https://zenodo.org/communities/vici_unravel) | Process data from Aspen Plus models of fossil-based and alternative-carbon chemical production, one record per process. | 20 records, 5 of them restricted | XLSX | CC BY 4.0 | 2025 |  | 2027-01-01 |

## Thermophysical properties

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [BigSolDB 2.2](https://zenodo.org/records/22648301) | Measured solubilities of organic compounds in organic solvents and water at various temperatures. | 125,752 values, 1,627 compounds, 221 solvents | CSV | CC BY 4.0 | 2026 | [DOI](https://doi.org/10.5281/zenodo.22648301) | 2027-01-01 |
| [CRAFTED](https://zenodo.org/records/10120180) | Simulated CO2 and N2 adsorption isotherms on metal-organic and covalent organic frameworks. | 97,704 isotherms, 1,357 materials | CIF and text files | CDLA-Sharing-1.0 | 2023 | [DOI](https://doi.org/10.5281/zenodo.10120180) | 2027-01-01 |
| [NIST ThermoML Archive](https://data.nist.gov/od/id/mds2-2422) | Experimental thermophysical and thermochemical property data from five journals, covering about 2003 to 2019. | 189 MB archive | XML, JSON | NIST licence statement (see record) | 2021 | [DOI](https://doi.org/10.18434/mds2-2422) | 2027-01-01 |

## Reactions and kinetics

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Chemical reactions from US patents](https://figshare.com/articles/dataset/Chemical_reactions_from_US_patents_1976-Sep2016_/5104873) | Reactions text-mined from United States patents published between 1976 and September 2016. | 4 archives, about 1.5 GB compressed | CML, reaction SMILES | CC0 | 2017 | [DOI](https://doi.org/10.6084/m9.figshare.5104873) | 2027-01-01 |
| [ChemKED database](https://github.com/pr-omethe-us/ChemKED-database) | Fundamental combustion experiments in a human- and machine-readable format, sorted by fuel. | 2,444 files | YAML | CC BY 4.0 | 2017 |  | 2027-01-01 |
| [Open Catalyst 2020 (OC20)](https://github.com/facebookresearch/fairchem/blob/main/docs/catalysts/datasets/oc20.md) | Density functional theory relaxations of adsorbates on catalyst surfaces for training machine learning models. | over 133 million DFT calculations, 82 adsorbates | LMDB, trajectory files | CC BY 4.0 | 2020 | [DOI](https://doi.org/10.1021/acscatal.0c04525) | 2027-01-01 |
| [Open Reaction Database](https://github.com/open-reaction-database/ord-data) | Structured records of organic reactions with conditions and outcomes, contributed by academia and industry. | about 4.9 million records | Parquet | CC BY-SA 4.0 | 2020 |  | 2027-01-01 |

## Optimization test problems

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [CUTEst SIF test problems](https://github.com/ralna/SIF) | Constrained and unconstrained nonlinear optimization test problems for use with CUTEst. | over 3,100 SIF files | SIF | BSD-3-Clause | 2000 |  | 2027-01-01 |
| [GDPlib](https://github.com/SECQUOIA/gdplib) | Generalized disjunctive programming models, including reactor, column, heat exchanger network and water network design. | 25 model folders | Pyomo (Python) | BSD-3-Clause | 2020 |  | 2027-01-01 |
| [MINLPLib](https://www.minlplib.org/) | Mixed-integer and continuous nonlinear programming instances with best known solutions and bounds. | 1,633 instances | GAMS, AMPL, OSiL, Pyomo and others | CC BY 4.0 | 2001 |  | 2027-01-01 |
| [MIPLIB 2017](https://miplib.zib.de/) | Mixed-integer programming instances from real applications, with a collection set and a benchmark set. | 1,065 instances, 240 in benchmark set | ZIP archives | not stated | 2018 |  | 2027-01-01 |
| [Pooling problem instances](https://github.com/poolinginstances/poolinginstances) | Randomly generated pooling problem instances based on the Haverly problem, with generation scripts and results. | 360 instances | GAMS .dat, JSON | MIT | 2018 |  | 2027-01-01 |
| [Pyomo MINLP Benchmarking](https://github.com/SECQUOIA/pyomo-MINLP-benchmarking) | MINLPLib problems converted to Pyomo, with benchmark scripts. |  | Pyomo (Python) | MIT | 2020 |  | 2027-01-01 |
| [QPLIB](https://qplib.zib.de/) | Discrete and continuous quadratic programming instances selected from 8,164 submissions. | 453 instances | not stated | CC BY 4.0 | 2018 | [DOI](https://doi.org/10.1007/s12532-018-0147-4) | 2027-01-01 |

## Control benchmarks

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Benchmark Simulation Models BSM1 and BSM2](https://github.com/wwtmodels/Benchmark-Simulation-Models) | Simulation benchmarks from an IWA task group for comparing control strategies of wastewater treatment plants. | 2 plant models | MATLAB/Simulink | not stated | 2020 |  | 2027-01-01 |
| [Cascaded Tanks Benchmark](https://data.4tu.nl/articles/dataset/Cascaded_Tanks_Benchmark_Combining_Soft_and_Hard_Nonlinearities/12960104) | Measured input-output data of a two-tank level system with overflow for nonlinear system identification. | estimation and test records | CSV, MAT | CC BY-SA 4.0 | 2020 | [DOI](https://doi.org/10.4121/12960104) | 2027-01-01 |
| [DaISy](https://homes.esat.kuleuven.be/~smc/daisy/) | Input-output datasets for system identification, including distillation, evaporator, dryer, pH neutralization and stirred tank reactor data. | 11 process industry datasets, plus other fields | compressed data files | not stated |  |  | 2027-01-01 |
| [PC-Gym](https://github.com/MaximilianB2/pc-gym) | Simulated process control problems for reinforcement learning, such as reactors, extraction, crystallization and tank systems. | more than 10 process models | Python | MIT | 2023 | [DOI](https://doi.org/10.48550/arXiv.2410.22093) | 2027-01-01 |
| [Tennessee Eastman Challenge Archive (GitHub copy)](https://github.com/camaramm/tennessee-eastman-challenge) | GitHub copy of the archive for the plant-wide control and fault detection problem. |  | C, MATLAB/Simulink | MIT (as stated in the repository) | 2017 |  | 2027-01-01 |
| [Tennessee Eastman Challenge Archive (Ricker)](https://depts.washington.edu/control/LARRY/TE/download.html) | Simulation codes and control strategies for the Tennessee Eastman plant-wide control problem, collected by N. Lawrence Ricker. | 1 process model, several control strategies | C, MATLAB/Simulink | not stated | 2015 |  | 2027-01-01 |

## Planning and scheduling

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Chemical industry planning and scheduling benchmark](https://zenodo.org/records/16681797) | Production planning and detailed scheduling instances derived from the Westenberger-Kallrath problem, with due dates, prices and costs. | instances sized by number of customer orders | ZIP archive | CC BY 4.0 | 2025 | [DOI](https://doi.org/10.5281/zenodo.16681797) | 2027-01-01 |
| [Flexible Job Shop Instances](https://github.com/SchedulingLab/fjsp-instances) | Collection of flexible job shop instances from seven published sources, with bounds. | 336 instances | text, JSON index | MIT | 2022 |  | 2027-01-01 |
| [OR-Library](https://people.brunel.ac.uk/~mastjjb/jeb/info.html) | Test data for many operations research problems, including lot sizing, flow shop, job shop and unit commitment. | dozens of problem classes | text | MIT | 1990 |  | 2027-01-01 |
| [PSPLIB](https://www.om-db.wi.tum.de/psplib/) | Resource-constrained project scheduling instances in single- and multi-mode variants, with solutions. | e.g. 480 single-mode instances with 30 jobs | text files in TGZ archives | not stated |  |  | 2027-01-01 |

## Energy and sustainability

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Amine emissions from a carbon capture plant](https://zenodo.org/records/5153417) | Raw and cleaned measurements from a carbon capture plant, used for forecasting amine emissions. | at least 7 raw measurement days | XLSX, pickle | CC BY 4.0 | 2021 | [DOI](https://doi.org/10.5281/zenodo.5153417) | 2027-01-01 |
| [DTI CO2 capture pilot plant data](https://zenodo.org/records/23377661) | Logs of a solvent-based CO2 capture pilot plant, including closed-loop economic model predictive control tests. | 2 campaigns, 2025 and 2026 | ZIP archives | CC BY 4.0 | 2026 | [DOI](https://doi.org/10.5281/zenodo.23377661) | 2027-01-01 |
| [Hotmaps industrial sites database](https://gitlab.com/hotmaps/industrial_sites/industrial_sites_Industrial_Database) | Georeferenced energy-intensive industrial sites in Europe with emissions, production, fuel demand and excess heat potentials. | over 5,000 sites | CSV | CC BY 4.0 | 2018 | [DOI](https://doi.org/10.5281/zenodo.4687147) | 2027-01-01 |
| [Load profiles of 50 industrial plants](https://zenodo.org/records/3899018) | Electric load profiles of small and mid-size industrial enterprises in Germany. | 50 plants, 1 year each, 15-minute resolution | CSV | CC BY 4.0 | 2020 | [DOI](https://doi.org/10.5281/zenodo.3899018) | 2027-01-01 |
| [U.S. Life Cycle Inventory Database (USLCI)](https://github.com/FLCAC-admin/uslci-content/blob/dev/docs/release_info/release-downloads.md) | Life cycle inventory data for materials, products and processes in the United States. | quarterly releases | openLCA, JSON-LD | not stated | 2026 |  | 2027-01-01 |

## Bioprocesses

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Erythromycin fermentation process dataset](https://zenodo.org/records/14619074) | Hourly data from industrial erythromycin fermentation batches produced in 2022, with chemical potency as target. | 406 batches, 23 process variables | CSV | CC BY 4.0 | 2025 | [DOI](https://doi.org/10.5281/zenodo.14619074) | 2027-01-01 |
| [In-silico CHO-K1 fed-batch runs](https://figshare.unimelb.edu.au/articles/dataset/400_000_in-silico_CHO-K1_fed-batch_runs_with_different_media_concentrations_feeding_strategies_and_initial_seeding_densities/28943096) | Simulated fed-batch cultures of antibody-producing CHO-K1 cells with varied media, feeding and seeding. | 400,000 runs, hourly profiles, 13 GB | ZIP archive | CC BY 4.0 | 2025 | [DOI](https://doi.org/10.26188/28943096) | 2027-01-01 |
| [IndPenSim penicillin fermentation data](https://data.mendeley.com/datasets/pdnjz7zz5x/2) | Simulated 100,000-litre penicillin fermentations with process and Raman measurements, including faulty batches. | 100 batches, about 2.5 GB | not stated | CC BY 4.0 | 2019 | [DOI](https://doi.org/10.17632/pdnjz7zz5x.2) | 2027-01-01 |

## Language models and agents

| Dataset | Description | Extent | Format | Licence | Year | DOI | Checked |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [ChemBench](https://huggingface.co/datasets/jablonkagroup/ChemBench) | Question-answer benchmark of language models in chemistry, including technical chemistry and safety. | 2,785 questions | Parquet | MIT | 2025 | [DOI](https://doi.org/10.48550/arXiv.2404.01475) | 2027-01-01 |
| [IndustryOR](https://huggingface.co/datasets/CardinalOperations/IndustryOR) | Operations research problems in natural language with optimal values, models and solutions. | 100 problems | JSON | CC BY-NC 4.0 | 2024 | [DOI](https://doi.org/10.1287/opre.2024.1233) | 2027-01-01 |
| [OperAItor](https://github.com/AISL-at-Imperial-College-London/operAItor) | Simulated acetone plant and benchmark for language model agents that respond to process faults (beta). | 1 plant, 4 action validators | Python | Apache-2.0 | 2026 | [DOI](https://doi.org/10.48550/arXiv.2611.05179) | 2027-01-01 |
