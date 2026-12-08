frameflaw-ketoenamine: 8 vasp jobs written by FrameFlaw (via reticore.jobs).

1. Add pseudopotentials: for VASP, put a POTCAR in every job directory, e.g.
       for d in */; do (cd "$d" && cat_potcar POSCAR > POTCAR); done
   (any script that concatenates PAW_PBE POTCARs in POSCAR species order).
2. Edit the #SBATCH/#PBS lines and module loads at the top of submit.sh, or
   regenerate with a server TOML (see the manual, "Running on a cluster").
3. Submit:   sbatch submit.sh      (or: qsub submit.sh / bash submit.sh)
4. When everything has finished, copy the folder back and run
       frameflaw collect .
   which writes results.csv and formation_energies.csv (or adsorption_energies.csv).
