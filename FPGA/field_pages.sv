// All strobes are single-cycle pulses in clk. A committed field has finished writing to SDRAM.
// Assert frame_boundary after retiring reads from the previous displayed page.
module field_pages (
    input  wire clk, reset, capture_abort,
    input  wire field_start, field_odd, field_commit, frame_boundary,
    output wire capture_enabled, write_page,
    output reg  display_valid, display_page
);
    typedef enum logic [2:0] {WAIT_EVEN, WRITE_EVEN, WAIT_ODD, WRITE_ODD, PAIR_READY} state_t;
    state_t state, next_state;
    reg swap;

    assign capture_enabled = (state == WRITE_EVEN || state == WRITE_ODD);
    assign write_page = ~display_page;

    always_comb begin
        next_state = state;
        swap = 1'b0;
        if (capture_abort) begin
            if (state != PAIR_READY)
                next_state = WAIT_EVEN;
        end else if (field_commit) begin
            case (state)
                WRITE_EVEN: next_state = WAIT_ODD;
                WRITE_ODD:  next_state = PAIR_READY;
                default: ;
            endcase
        end

        // Complete the handover before accepting the next field on the same edge.
        if (frame_boundary && next_state == PAIR_READY) begin
            swap = 1'b1;
            next_state = WAIT_EVEN;
        end

        if (!capture_abort && field_start && next_state != PAIR_READY) begin
            if (!field_odd)
                next_state = WRITE_EVEN;
            else if (next_state == WAIT_ODD)
                next_state = WRITE_ODD;
            else
                next_state = WAIT_EVEN;
        end
    end

    always_ff @(posedge clk) begin
        if (reset) begin
            state <= WAIT_EVEN;
            display_valid <= 1'b0;
            display_page <= 1'b0;
        end else begin
            state <= next_state;
            if (swap) begin
                display_page <= ~display_page;
                display_valid <= 1'b1;
            end
        end
    end
endmodule
