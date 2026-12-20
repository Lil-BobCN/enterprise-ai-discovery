for group in A B S Q K F G; do
 for arm in c1 t1 t2 c2; do
  python3 -B bakery.py "$group$arm"
 done
done
