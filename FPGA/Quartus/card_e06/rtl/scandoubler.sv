module scandoubler (
    input wire clk_27m, aga_c28d, aga_hs_n, aga_vs_n, aga_blank,
    input wire [23:0] aga_rgb,
    output logic [11:0] tx_d, output logic tx_de,tx_hs,tx_vs,tx_clk,
    input wire hpd, inout wire ddc_scl,ddc_sda, output wire tx_enable,
    output wire sdram_clk,sdram_cke,sdram_cs_n,sdram_ras_n,sdram_cas_n,sdram_we_n,
    output wire [11:0] sdram_a, output wire [1:0] sdram_ba,sdram_dqm,
    inout wire [15:0] sdram_dq
);
    wire clk,locked;
    clock_108 pll(.refclk(clk_27m),.sys_clk(clk),.ram_clk(sdram_clk),.locked(locked));
    (* altera_attribute="-name SYNCHRONIZER_IDENTIFICATION FORCED" *) logic [2:0] sr_sys,sr_in;
    always_ff @(posedge clk or negedge locked)
        if(!locked)sr_sys<=0;else sr_sys<={sr_sys[1:0],1'b1};
    always_ff @(negedge aga_c28d or negedge locked)
        if(!locked)sr_in<=0;else sr_in<={sr_in[1:0],1'b1};
    wire reset=!sr_sys[2],reset_in=!sr_in[2];
    (* altera_attribute="-name SYNCHRONIZER_IDENTIFICATION FORCED" *) logic [2:0] plug;
    always_ff @(posedge clk)if(reset)plug<=0;else plug<={plug[1:0],hpd};
    assign tx_enable=plug[2] && !reset;
    // Fixed 576p50 video-only mode. Release the two open-drain DDC lines.
    assign ddc_scl=1'bz;
    assign ddc_sda=1'bz;

    logic [1:0] phase;
    wire tick=phase==3;
    wire [9:0] x,y;wire de,hs_n,vs_n,vblank_start,display_valid;
    wire [23:0] pixel;
    video_576p timing(.*);

    // Data changes a quarter pixel before each TFP410 latching edge.
    // EDGE=1: DATA[11:0] first on the rising edge, DATA[23:12] on falling.
    always_ff @(posedge clk)begin
        if(reset)begin phase<=0;tx_d<=0;tx_de<=0;tx_hs<=1;tx_vs<=1;tx_clk<=0;end
        else begin
            phase<=phase+1'b1;
            case(phase)
                0:begin tx_d<=de?pixel[11:0]:12'd0;tx_de<=de;tx_hs<=hs_n;tx_vs<=vs_n;end
                1:tx_clk<=1;
                2:tx_d<=de?pixel[23:12]:12'd0;
                3:tx_clk<=0;
            endcase
        end
    end
    wire cap_empty,cap_odd,cap_lace,cap_pop;
    wire [8:0] cap_line,cap_pair_address;wire [15:0] cap_field;wire [47:0] cap_pair;
    aga_capture capture(.reset_mem(reset),.pop(cap_pop),.pair_address(cap_pair_address),
        .pair_data(cap_pair),.empty(cap_empty),.odd(cap_odd),.interlaced(cap_lace),
        .line_number(cap_line),.field_number(cap_field),.*);
    wire mem_ready,mem_done,req,wr,write_take,read_valid,initialized;
    wire [21:0] mem_address;wire [2:0] bursts_minus_one;wire [15:0] write_data,read_data;
    frame_store frames(.*);
    sdram_stream memory(.ready(mem_ready),.done(mem_done),.write_req(wr),.address(mem_address),.*);
endmodule
