#!/bin/bash
# Submit every formation-energy bundle
set -e
(cd boronate && sbatch submit.sh)
(cd imine && sbatch submit.sh)
(cd ketoenamine && sbatch submit.sh)
(cd triazine && sbatch submit.sh)
