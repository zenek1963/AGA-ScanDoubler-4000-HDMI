`timescale 1ns/1ps
module tb_weave;
    reg clk=0, reset=0, capture_abort=0, field_start=0, field_odd=0, field_commit=0, frame_boundary=0;
    wire capture_enabled, write_page, display_valid, display_page;
    field_pages pages(.*);
    reg page=0, parity=0;
    reg [8:0] line_number=0, pair_number=0;
    reg [23:0] pixel0, pixel1;
    wire valid; wire [21:0] first_word; wire [15:0] word0,word1,word2;
    pal_weave_layout layout(.page(page),.field_odd(parity),.field_line(line_number),
        .column_pair(pair_number),.valid(valid),.first_word(first_word),.pixel0(pixel0),.pixel1(pixel1),
        .word0(word0),.word1(word1),.word2(word2));
    task tick(input bit start_p, odd_p, commit_p, boundary_p, abort_p);
        begin
            {field_start,field_odd,field_commit,frame_boundary,capture_abort} =
                {start_p,odd_p,commit_p,boundary_p,abort_p};
            #2; clk=1; #2; clk=0; #1;
        end
    endtask
    task check_state(input bit writing, displayed, bank);
        if ({capture_enabled,display_valid,display_page,write_page} !== {writing,displayed,bank,!bank})
            $fatal(1,"page ownership mismatch at %0t",$time);
    endtask
    integer buf_num,y,x,total;
    initial begin
        reset=1; tick(0,0,0,0,0); reset=0;check_state(0,0,0);
        tick(1,1,0,0,0);check_state(0,0,0); // isolated odd field
        tick(1,0,0,0,0);check_state(1,0,0);
        tick(1,1,0,0,0);check_state(0,0,0); // first field truncated
        tick(1,0,0,0,0);tick(0,0,1,0,0);tick(1,1,0,0,0);check_state(1,0,0);
        tick(0,0,1,0,1);tick(0,0,0,1,0);check_state(0,0,0); // aborted odd commit
        tick(1,0,0,0,0);tick(1,1,1,0,0);tick(0,0,1,0,0);check_state(0,0,0);
        tick(1,0,0,0,0);check_state(0,0,0); // pending page blocks capture
        tick(1,0,0,1,0);check_state(1,1,1); // swap and new capture coincide
        tick(0,0,0,1,0);check_state(1,1,1); // repeat displayed frame
        tick(1,0,1,0,0);check_state(1,1,1); // repeated even restarts the pair
        tick(1,1,1,0,0);check_state(1,1,1);
        tick(1,0,1,1,0);check_state(1,1,0); // commit, swap and accept next
        total=0;
        for(buf_num=0;buf_num<2;buf_num=buf_num+1)
            for(y=0;y<576;y=y+1)
                for(x=0;x<360;x=x+1) begin
                    page=buf_num; parity=y%2; line_number=y/2; pair_number=x;
                    pixel0=24'h1939ae^(x+y*360);pixel1=24'hc50ec3^(x*7+y*360);
                    #1;
                    if(valid !== 1 || first_word !== total*3 ||
                       word0 !== pixel0[23:8] || word1 !== {pixel0[7:0],pixel1[23:16]} ||
                       word2 !== pixel1[15:0]) $fatal(1,"layout mismatch page=%d y=%d x=%d",buf_num,y,x);
                    total=total+1;
                end
        line_number=288;#1;if(valid !== 0)$fatal(1,"line limit");
        line_number=0;pair_number=360;#1;if(valid !== 0)$fatal(1,"column limit");
        $display("PASS field page ownership, RGB888 packing and %0d two-pixel groups",total);
        $finish;
    end
endmodule
