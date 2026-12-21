# 14-Bus Power System Short-Circuit Analysis

## Project Overview

This project performs short-circuit analysis on a custom-developed 14-bus, 110/33 kV power system using Python and Pandapower.

The study evaluates symmetrical and unsymmetrical short-circuit faults under maximum and minimum fault conditions. It analyses fault currents at buses, transmission lines and transformers, and presents the results through comparative plots and CSV reports.

The objective is to understand fault behaviour in a multi-voltage power system and examine the importance of short-circuit studies in power-system protection and equipment assessment.

**Note:** This is a custom-developed 14-bus network, not the standard IEEE 14-bus benchmark system.

## Project Objectives

- Develop a custom 14-bus, 110/33 kV electrical network.
- Perform three-phase short-circuit analysis.
- Perform line-to-line short-circuit analysis.
- Perform single-line-to-ground short-circuit analysis.
- Evaluate maximum and minimum short-circuit conditions.
- Calculate initial symmetrical, peak and thermal equivalent short-circuit currents.
- Analyse fault-current results at buses, lines and transformers.
- Compare fault-current levels across different fault types.
- Export simulation results for further engineering analysis.

## Network Configuration

The network consists of:

| Component | Configuration |
|---|---|
| Total buses | 14 |
| Voltage levels | 110 kV and 33 kV |
| External grid | 1 |
| Generators | 4 |
| Transmission lines | 17 |
| Transformers | 3 |
| Loads | 11 |
| System frequency | 50 Hz |
| System base power | 100 MVA |

The system includes interconnected transmission buses, generating units, step-down transformers and loads operating at two voltage levels.

## Short-Circuit Studies

Three types of faults are investigated:

### 1. Three-Phase Fault (3PH)

A symmetrical fault involving all three phases.

The study evaluates the initial symmetrical short-circuit current and associated peak and thermal equivalent currents.

### 2. Line-to-Line Fault (LL)

An unsymmetrical fault involving two phases.

The analysis considers the influence of positive- and negative-sequence impedances on fault-current levels.

### 3. Single-Line-to-Ground Fault (LG)

An unsymmetrical fault involving one phase and ground.

The analysis considers positive-, negative- and zero-sequence impedances, including the effects of transformer connections and grounding assumptions.

## Maximum and Minimum Fault Analysis

Both maximum and minimum short-circuit conditions are evaluated.

- **Maximum fault condition:** Used to examine higher prospective fault-current levels, which are important when assessing the interrupting duty of circuit breakers and other equipment.
- **Minimum fault condition:** Used to examine lower fault-current levels, which are important when considering protection sensitivity and fault detection.

The minimum fault calculation uses an assumed line end temperature of 90°C. The network parameters and calculation assumptions are documented as part of the model.

## Short-Circuit Parameters Analysed

| Parameter | Description |
|---|---|
| `ikss_ka` | Initial symmetrical short-circuit current |
| `ip_ka` | Peak short-circuit current |
| `ith_ka` | Thermal equivalent short-circuit current |
| `ikss_hv_ka` | Transformer HV-side initial symmetrical fault current |
| `ikss_lv_ka` | Transformer LV-side initial symmetrical fault current |

These parameters are extracted from Pandapower short-circuit calculation results.

## Network Diagram

The project generates a network topology diagram showing the buses, transmission lines, generators, loads and transformers.

Save the generated network diagram as:

`14Bus_SLD.png`

This diagram provides a visual overview of the custom-developed network.

## Results and Visualisation

The project generates individual fault-analysis results and comparative visualisations.

### Generated Results

- Bus short-circuit current results.
- Transmission-line short-circuit current results.
- Transformer HV- and LV-side short-circuit current results.
- Maximum and minimum fault-current comparisons.
- Comparative analysis of 3PH, LL and LG faults.

### Output Files

The simulation exports CSV files containing the calculated results.

| Output | Description |
|---|---|
| `3ph_Bus_MaxResults.csv` | Maximum three-phase bus fault results |
| `3ph_Bus_MinResults.csv` | Minimum three-phase bus fault results |
| `LL_Bus_MaxResults.csv` | Maximum line-to-line bus fault results |
| `LL_Bus_MinResults.csv` | Minimum line-to-line bus fault results |
| `LG_Bus_MaxResults.csv` | Maximum line-to-ground bus fault results |
| `LG_Bus_MinResults.csv` | Minimum line-to-ground bus fault results |
| `*_Line_*.csv` | Transmission-line fault results |
| `*_Trafo_*.csv` | Transformer fault results |
| `FaultCompare_Plot.png` | Comparison of maximum and minimum fault currents |
| `14Bus_SLD.png` | Network topology diagram |

The project also generates individual plots for the different fault cases.

## Technologies and Tools

- Python
- Pandapower
- NumPy
- Pandas
- Matplotlib
- Spyder IDE

## Installation

Install the required Python libraries:

```bash
pip install pandapower numpy pandas matplotlib
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/SRIRAAM10/14-Bus-Power-System-Short-Circuit-Analysis.git
```

2. Navigate to the project directory:

```bash
cd 14-Bus-Power-System-Short-Circuit-Analysis
```

3. Run the Python script:

```bash
python faultana.py
```

4. The program creates the custom network, performs the short-circuit studies and exports the result files and visualisations.

## Modelling Assumptions and Limitations

- The network is custom-developed for academic and simulation purposes.
- Certain generator, external-grid, line and transformer parameters are assumed due to the absence of actual utility equipment data.
- Zero-sequence line and transformer parameters are based on stated modelling assumptions.
- The minimum fault case uses an assumed line operating temperature of 90°C.
- Calculated results depend on the accuracy of the input network parameters and grounding configuration.
- Pandapower transformer and branch short-circuit result calculations have documented implementation limitations; branch results should be interpreted with appropriate caution.
- This study is not a validated utility protection-coordination study or an equipment compliance assessment.

## Engineering Relevance

Short-circuit analysis is an important part of power-system planning, design and protection engineering.

The results of this project help demonstrate how fault-current levels vary with fault type, network location, system configuration and sequence impedance.

The study also provides a foundation for further work involving:

- Circuit-breaker interrupting-capacity assessment.
- Protection sensitivity studies.
- Relay and protection coordination.
- Equipment short-circuit withstand assessment.
- Power-system planning and network development.

## Author

**Sriraam**

Electrical and Electronics Engineering Graduate

GitHub: [SRIRAAM10](https://github.com/SRIRAAM10)
