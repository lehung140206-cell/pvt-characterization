# Adapted from the documented fixed-netlist analysis.
set lib $::env(LIB)
read_libs [file join $::env(LIB_DIR) ${lib}.lib]
read_netlist $::env(STA_NETLIST) -top sequential_timing
read_sdc baseline.sdc
init_design
check_timing > ${lib}_check_timing.rpt
update_timing
report_timing -late -from [all_registers -output_pins] -to [all_registers -data_pins] -max_paths 10 > ${lib}_setup.rpt
report_timing -early -from [all_registers -output_pins] -to [all_registers -data_pins] -max_paths 10 > ${lib}_hold.rpt
exit
