`timescale 1ns/1ps
module tb_card;
    logic clk_27m=0,aga_c28d=0,hpd=0;always #18.519 clk_27m=~clk_27m;always #17.621 aga_c28d=~aga_c28d;
    logic aga_hs_n=1,aga_vs_n=1,aga_blank=1;logic [23:0] aga_rgb=0;
    wire [11:0] tx_d;wire tx_de,tx_hs,tx_vs,tx_clk,tx_enable,ddc_scl,ddc_sda;
    wire sdram_clk,sdram_cke,sdram_cs_n,sdram_ras_n,sdram_cas_n,sdram_we_n;
    wire [11:0] sdram_a;wire [1:0] sdram_ba,sdram_dqm;wire [15:0] sdram_dq;
    scandoubler dut(.*);
    mt48_model ram(.clk(sdram_clk),.reset(dut.reset),.*);
    int lace=0;initial begin if(!$value$plusargs("lace=%d",lace))lace=0;#2500;hpd=1;end
    function automatic [23:0] color(input integer x,y);
        color={8'(x^8'h9b),8'(y^(x>>3)^8'h52),8'((x*13)^(y*7)^8'had)};
    endfunction
    int h=0,field_age=0,raw_line=0,field=0,field_len;
    bit odd_field=0;
    always @(posedge aga_c28d)begin
        field_len=lace?312*1816+908:312*1816;
        if(h==0)raw_line++;
        if(field_age==0)begin raw_line=0;odd_field=h==908;field++;end
        aga_hs_n=(h>=120);aga_vs_n=(field_age>=3*1816);
        aga_blank=(h<273 || h>=1713 || raw_line<20 || raw_line>=308);
        aga_rgb=aga_blank ? 24'h0 :
            color((h-273)/2,lace ? ((raw_line-20)*2+int'(odd_field)) : raw_line-20);
        h=(h==1815)?0:h+1;field_age=(field_age==field_len-1)?0:field_age+1;
    end
    logic [11:0] lo;bit active,old_vs=1,check_frame=0,seen_enabled=0;
    int out_x=0,out_y=0,checked=0,frames=0;
    always @(posedge tx_clk)begin
        lo=tx_d;active=tx_de;
        if(tx_enable)seen_enabled=1;
        if(old_vs && !tx_vs)begin
            if(check_frame)begin
                if(checked!=720*576 || out_y!=576 || !seen_enabled)$fatal(1,"incomplete output");
                $display("PASS board simulation PAL lace=%0d: 414720 physical TFP410 pixels, complete frame, refresh active",lace);
                $finish;
            end
            frames++;out_y=0;out_x=0;
        end
        old_vs=tx_vs;
    end
    always @(negedge tx_clk)if(active)begin
        if(!check_frame && out_x==0 && out_y==0 && {tx_d,lo}===color(0,0))check_frame=1;
        if(check_frame)begin
            if({tx_d,lo}!==color(out_x,lace?out_y:out_y/2))
                $fatal(1,"pixel (%0d,%0d): got %06h expect %06h",out_x,out_y,{tx_d,lo},color(out_x,lace?out_y:out_y/2));
            checked++;
        end
        out_x++;
        if(out_x==720)begin out_x=0;out_y++;end
    end
    initial begin repeat(14) #20000000; $fatal(1,"no correct frame: lace=%0d input fields=%0d output frames=%0d",lace,field,frames); end
endmodule
