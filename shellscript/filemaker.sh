read -p 'Enter Directory name: ' dir
echo $dir
read -p 'Enter File name: ' file
echo $file

mkdir $dir
touch $dir/$file
echo 'Hello' >> $dir/$file
cd $dir
echo 'world' >> $dir/$file
cat $file 
