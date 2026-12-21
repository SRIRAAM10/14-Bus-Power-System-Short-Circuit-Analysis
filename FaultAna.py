
import pandapower as pp
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pandapower.networks as pn
import pandapower.shortcircuit as sc
import pandapower.plotting as plot

# Creation of IEEE 14 Bus Transmission System
def create_network():

    grid = pp.create_empty_network(name="Grid", f_hz=50, sn_mva=100)

    # Creating 110,33 KV bus
    nbus = 14
    vn = 110

    for i in range(nbus):
        if(i > 8):
            vn = 33

        pp.create_bus(grid, vn_kv=vn, name=f"Bus{i+1}")

    # Creating slack generator
    pp.create_ext_grid(
        grid, 0, vm_pu=1.02,
        s_sc_max_mva=5000,
        s_sc_min_mva=4000,
        # Assumed
        rx_max=0.1,
        rx_min=0.1,
        x0x_max=0.7,
       r0x0_max=0.1,
       x0x_min=0.7,
       r0x0_min=0.1
    )

    # Creating generator parameters
    gen_data = [
        # bus, p_mw, sn_mva, vm_pu
        (1, 80, 100, 1.02),
        (2, 60, 80, 1.02),
        (7, 40, 60, 1.02),
        (12, 25, 40, 1.01)
    ]

    for b, p, s, v in gen_data:
        pp.create_gen(
            grid,
            b,
            p_mw=p,
            sn_mva=s,
            vm_pu=v,
            xdss_pu=0.2,
            rdss_ohm=0.01,
            cos_phi=0.85,
            pg_percent=0,
            vn_kv=grid.bus.at[b, "vn_kv"],
            name=f"Generator {b+1}"
        )

    # Creating transmission lines
    line_data = [

        (0, 1, 20, 110),
        (0, 4, 25, 110),
        (1, 2, 15, 110),
        (1, 3, 20, 110),
        (1, 4, 18, 110),
        (2, 3, 15, 110),
        (3, 4, 10, 110),
        (3, 6, 20, 110),
        (4, 5, 15, 110),
        (5, 6, 12, 110),
        (5, 7, 20, 110),
        (6, 7, 15, 110),
        (6, 8, 20, 110),
        (9, 12, 8, 33),
        (10, 12, 6, 33),
        (11, 13, 7, 33),
        (12, 13, 5, 33)
    ]

    for f, t, length, voltage in line_data:

        if(voltage == 110):
            r = 0.08
            x = 0.35
            c = 10
            imax = 0.60

        else:
            r = 0.12
            x = 0.38
            c = 12
            imax = 0.40

        pp.create_line_from_parameters(
            grid,
            from_bus=f,
            to_bus=t,
            length_km=length,
            r_ohm_per_km=r,
            x_ohm_per_km=x,
            c_nf_per_km=c,
            max_i_ka=imax,
            # Assumption
            r0_ohm_per_km=3*r,
            x0_ohm_per_km=3*x,
            c0_nf_per_km=c,
            name=f"Line {f+1}-{t+1}"
        )

    # Creating transformers
    trafo_data = [
        # HV bus, LV bus, sn_mva, vn_hv_kv, vn_lv_kv
        (4, 9, 40, 110, 33),
        (6, 10, 40, 110, 33),
        (8, 11, 40, 110, 33)
    ]

    for hv, lv, sn, vhv, vlv in trafo_data:

        pp.create_transformer_from_parameters(
            grid,
            hv_bus=hv,
            lv_bus=lv,
            sn_mva=sn,
            vn_hv_kv=vhv,
            vn_lv_kv=vlv,
            vk_percent=10,
            vkr_percent=0.5,
            pfe_kw=30,
            i0_percent=0.1,
            shift_degree=30,
            vector_group="Dyn",
            # Assumed
            vk0_percent=10,
            vkr0_percent=0.5,
            si0_hv_partial=0.9,
            mag0_percent=100,
            mag0_rx=0,
            rn_ohm=0,
            xn_ohm=0,
            name=f"Transformer {hv+1}"
        )

    # Adding loads
    load_data = [
        # bus_index, p_mw, q_mvar
        (3, 20, 10),
        (4, 25, 12),
        (5, 15, 8),
        (6, 20, 10),
        (8, 15, 7),
        (9, 10, 5),
        (10, 8, 4),
        (11, 12, 6),
        (12, 10, 5),
        (13, 15, 7),
        (2, 5, 2)
    ]

    for b, p, q in load_data:

        pp.create_load(
            grid,
            bus=b,
            p_mw=p,
            q_mvar=q,
            name=f"Load {b+1}"
        )

    return grid


# Load flow analysis
def load_flow(grid):

    pp.runpp(grid, algorithm="nr")

# Returning bus results for fault analysis

def Bus_Results(grid):
    bus_list_fault = []
    for bus in grid.bus.index:
        bus_list_fault.append({
            "Bus": grid.bus.at[bus,"name"],
            "Voltage_kV": grid.bus.at[bus, "vn_kv"],
            "SC Current": grid.res_bus_sc.at[bus,"ikss_ka"],
            "Peak Current"  : grid.res_bus_sc.at[bus,"ip_ka"],
            "Thermal Rating of Current": grid.res_bus_sc.at[bus,"ith_ka"]
            })

    bus_list_pd = pd.DataFrame(bus_list_fault)
    
    print("------BUS FAULT RESULTS------")

    print(bus_list_pd)
    return bus_list_pd
    
# Returning Line Results

def Line_Results(grid):
    line_list_fault=[]
    
    
    for line in grid.line.index:
        line_list_fault.append({
            "Line": grid.line.at[line,"name"],
            "SC Current": grid.res_line_sc.at[line,"ikss_ka"],
            "Peak Current"  : grid.res_line_sc.at[line,"ip_ka"],
            "Thermal Rating of Current": grid.res_line_sc.at[line,"ith_ka"]
            
            })
    line_list_pd=pd.DataFrame(line_list_fault)
    print("\n------LINE RESULTS------")
    print(line_list_pd)
    return line_list_pd
    
# Returning Transformer Results

def Trafo_Results(grid):
    trafo_list_fault=[]
    for trafo in grid.trafo.index:
        trafo_list_fault.append({
            "Transformer": grid.trafo.at[trafo,"name"],
            "SC HV Current": grid.res_trafo_sc.at[trafo,"ikss_hv_ka"],
            "SC LV Current": grid.res_trafo_sc.at[trafo,"ikss_lv_ka"]
            
            
            })
    trafo_list_pd=pd.DataFrame(trafo_list_fault)
    print("\n------TRANSFORMER RESULTS------")
    print(trafo_list_pd)
    return trafo_list_pd
    
# Max Fault Analysis

def Max_Fault_Analysis(grid,faulttype):
    sc.calc_sc(
        grid,
        fault=f"{faulttype}",
        case="max",
        ip=True,
        ith=True,
        tk_s=1,
        branch_results=True
    )

# Min Fault Analysis

def Min_Fault_Analysis(grid,faulttype):
    grid.line["endtemp_degree"]=90
    sc.calc_sc(
        grid,
        fault=f"{faulttype}",
        case="min",
        ip=True,
        ith=True,
        tk_s=1,
        branch_results=True
    )
       
# Three-phase short-circuit analysis
def Sym_3ph_Fault(grid):
    
    Max_Fault_Analysis(grid,"3ph")
    bus_list_pd=Bus_Results(grid)
    line_list_pd=Line_Results(grid)
    trafo_list_pd=Trafo_Results(grid)

    # Writting into CSV File
    bus_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\3ph_Bus_MaxResults.csv",index=False)
    line_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\3ph_Line_MaxResults.csv",index=False)
    trafo_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\3ph_Trafo_MaxResults.csv",index=False)
    
    plot_graph(bus_list_pd,line_list_pd,trafo_list_pd,grid,"3phMax_Results","Max_3phfault_Analysis")
    
    Min_Fault_Analysis(grid,"3ph")
    bus_listmin_pd=Bus_Results(grid)
    line_listmin_pd=Line_Results(grid)
    trafo_listmin_pd=Trafo_Results(grid)

    # Writting into CSV File
    bus_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\3ph_Bus_MinResults.csv",index=False)
    line_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\3ph_Line_MinResults.csv",index=False)
    trafo_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\3ph_Trafo_MinResults.csv",index=False)
    
    plot_graph(bus_listmin_pd,line_listmin_pd,trafo_listmin_pd,grid,"3phMin_Results","Min_3phfault_Analysis")
    return bus_listmin_pd,bus_list_pd
    
# Line to Ground short-circuit analysis

def LG_Fault(grid):
    
    Max_Fault_Analysis(grid,"1ph")
    bus_list_pd=Bus_Results(grid)
    line_list_pd=Line_Results(grid)
    trafo_list_pd=Trafo_Results(grid)

    # Writting into CSV File
    bus_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LG_Bus_MaxResults.csv",index=False)
    line_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LG_Line_MaxResults.csv",index=False)
    trafo_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LG_Trafo_MaxResults.csv",index=False)
    
    plot_graph(bus_list_pd,line_list_pd,trafo_list_pd,grid,"LGMax_Results","Max_LGfault_Analysis")
    
    Min_Fault_Analysis(grid,"1ph")
    bus_listmin_pd=Bus_Results(grid)
    line_listmin_pd=Line_Results(grid)
    trafo_listmin_pd=Trafo_Results(grid)

    # Writting into CSV File
    bus_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LG_Bus_MinResults.csv",index=False)
    line_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LG_Line_MinResults.csv",index=False)
    trafo_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LG_Trafo_MinResults.csv",index=False)
    
    plot_graph(bus_listmin_pd,line_listmin_pd,trafo_listmin_pd,grid,"LGMin_Results","Min_LGfault_Analysis")
    return bus_listmin_pd,bus_list_pd
    
# Line to Linw short circuit analysis

def LL_Fault(grid):
    
    Max_Fault_Analysis(grid,"2ph")
    bus_list_pd=Bus_Results(grid)
    line_list_pd=Line_Results(grid)
    trafo_list_pd=Trafo_Results(grid)

    # Writting into CSV File
    bus_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LL_Bus_MaxResults.csv",index=False)
    line_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LL_Line_MaxResults.csv",index=False)
    trafo_list_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LL_Trafo_MaxResults.csv",index=False)
    
    plot_graph(bus_list_pd,line_list_pd,trafo_list_pd,grid,"LLMax_Results","Max_LL_Fault_Analysis")
    
    Min_Fault_Analysis(grid,"2ph")
    bus_listmin_pd=Bus_Results(grid)
    line_listmin_pd=Line_Results(grid)
    trafo_listmin_pd=Trafo_Results(grid)

    # Writting into CSV File
    bus_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LL_Bus_MinResults.csv",index=False)
    line_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LL_Line_MinResults.csv",index=False)
    trafo_listmin_pd.to_csv(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\LL_Trafo_MinResults.csv",index=False)
    
    plot_graph(bus_listmin_pd,line_listmin_pd,trafo_listmin_pd,grid,"LLMin_Results","Min_LLfault_Analysis")
    return bus_listmin_pd,bus_list_pd
   
# Plotting graphs

def plot_graph(bus_list,line_list,trafo_list,grid,name,title):
   bus=list(grid.bus.index+1)
   trafo=list(grid.trafo.index+1)
   line=list(grid.line.index+1)
    
    
   fig,ax=plt.subplots(2,2)
   fig.suptitle(f"{title}",fontsize=16,fontweight="bold")
   ax[0,0].plot(bus, bus_list["SC Current"])
   ax[0,0].set_title("Bus SC Current")
   ax[0,0].set_xlabel("Bus")
   ax[0,0].set_ylabel("Current (kA)")
   ax[0,0].grid(True)
   ax[0,1].plot(line, line_list["SC Current"])
   ax[0,1].set_title("Line SC Current")
   ax[0,1].set_xlabel("Line")
   ax[0,1].set_ylabel("Current (kA)")
   ax[0,1].grid(True)
   ax[1,0].plot(trafo, trafo_list["SC HV Current"],label="HV Current")
   ax[1,0].plot(trafo,trafo_list["SC LV Current"],label="LV Current")
   ax[1, 0].set_title("Transformer SC Current")
   ax[1,0].set_xlabel("Transformer")
   ax[1,0].set_ylabel("Current (kA)")
   ax[1,0].set_xticks(trafo)
   ax[1,0].grid(True)
   ax[1,0].legend()
   fig.delaxes(ax[1, 1])
   plt.tight_layout()
   fig.savefig(rf"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\{name}_Plot.png",dpi=300,bbox_inches="tight")
   plt.show()
    
# Comparing faults btw different buses

def plot_graphs_faults(busmin3ph,busmax3ph,busminll,busmaxll,busminlg,busmaxlg,grid):
    bus=list(grid.bus.index+1)
    
     
     
    fig,ax=plt.subplots(1,2)
    fig.suptitle("Comparision of Min and Max currents of all types of faults",fontsize=16,fontweight="bold")
    ax[0].plot(bus,busmax3ph["SC Current"],label="3ph Fault")
    ax[0].plot(bus,busmaxll["SC Current"],label="LL Fault")
    ax[0].plot(bus,busmaxlg["SC Current"],label="LG Fault")
    ax[0].set_title("Max SC Current")
    ax[0].set_xlabel("Bus")
    ax[0].set_ylabel("Current (kA)")
    ax[0].legend()
    ax[0].grid(True)
    ax[1].plot(bus,busmin3ph["SC Current"],label="3ph Fault")
    ax[1].plot(bus,busminll["SC Current"],label="LL Fault")
    ax[1].plot(bus,busminlg["SC Current"],label="LG Fault")
    ax[1].set_title("Min SC Current")
    ax[1].set_xlabel("Bus")
    ax[1].set_ylabel("Current (kA)")
    ax[1].legend()
    ax[1].grid(True)
    plt.tight_layout()
    
    
    fig.savefig(r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\FaultCompare_Plot.png",dpi=300,bbox_inches="tight")
    plt.show()
    generate_sld(grid)

def generate_sld(grid):
    plot.create_generic_coordinates(grid)
    fig, ax = plt.subplots(figsize=(14, 10))
    plot.simple_plot(
        grid,
        ax=ax,
        plot_loads=True,
        plot_gens=True,
        bus_size=1.5,
        ext_grid_size=1.5,
        load_size=1.0,
        line_width=1.5,
        gen_size=1.5,
        trafo_size=1.5
        
        
        )
    ax.set_title(
    "14-Bus Power System – Single-Line Network Diagram",
    fontsize=15,
    fontweight="bold"
)

    fig.savefig(
    r"C:\Users\madur\OneDrive\Documents\EEE Projects\Fault_Analysis\14Bus_SLD.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

    plt.show()
    plt.close(fig)
    
    
    
    
grid = create_network()

busminll,busmaxll=LL_Fault(grid)
busminlg,busmaxlg=LG_Fault(grid)
busmin3ph,busmax3ph=Sym_3ph_Fault(grid)
plot_graphs_faults(busmin3ph,busmax3ph,busminll,busmaxll,busminlg,busmaxlg,grid)

