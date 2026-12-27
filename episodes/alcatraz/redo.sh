# re-render the changed shots in 3 processes (existing frames are kept)
cd "$(dirname "$0")"; export PYTHONPATH=../..
python3 ../../render.py full a_reach o_read q_marsh f_make > r0.log 2>&1 &
python3 ../../render.py full c_trio o_expert p_path i_sound > r1.log 2>&1 &
python3 ../../render.py full r_wink l_beds c_morris > r2.log 2>&1 &
wait; ls frames/?????.jpg | wc -l; grep -h "Error:" r?.log
