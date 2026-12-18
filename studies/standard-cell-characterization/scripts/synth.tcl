# Adapted from the documented mapping-only flow.
set cell $::env(CELL)
set rtl $::env(RTL_DIR)
read_libs $::env(LIB_FILE)
read_hdl -sv [file join $rtl ${cell}.sv]
elaborate $cell
set_db syn_generic_effort medium
set_db syn_map_effort medium
syn_generic
syn_map
report_power > power.rpt
report_area > area.rpt
report_qor > qor.rpt
write_hdl > ${cell}_netlist.sv
write_sdf -timescale ns -nonegchecks -recrem split -edges check_edge -setuphold split > delay.sdf
exit
