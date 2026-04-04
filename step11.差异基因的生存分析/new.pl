
use strict;
use warnings;
use utf8;


my $followFile = "time.txt";
my $expFile = "symbol.txt";
my $sampleFile = "all";
my $geneFile = "intersectGenes.txt";


unless (-f $followFile) {
    print "$followFile is not exists!\n";
    exit;
}
unless (-f $expFile) {
    print "$expFile is not exists!\n";
    exit;
}

my %geneHash = ();
if ($geneFile ne 'all') {
    open(my $rf_gene, "<", $geneFile) or die "Cannot open $geneFile: $!";
    while (my $line = <$rf_gene>) {
        next if $. == 1;
        chomp($line);
        my @arr = split(/\t/, $line);
        $geneHash{$arr[0]} = 1;
    }
    close($rf_gene);
}

my %sampleHash = ();
if ($sampleFile ne 'all') {
    open(my $rf_sample, "<", $sampleFile) or die "Cannot open $sampleFile: $!";
    while (my $line = <$rf_sample>) {
        chomp($line);
        $line =~ s/\s+//g;
        $sampleHash{$line} = 1;
    }
    close($rf_sample);
}

my %hash = ();
open(my $rf_time, "<", $followFile) or die "Cannot open $followFile: $!";
while (my $line = <$rf_time>) {
    next if $line =~ /^\s*$/;
    chomp($line);
    my @arr = split(/\t/, $line);
    my $sampleName = shift(@arr);
    $hash{$sampleName} = "$arr[0]\t$arr[1]";
}
close($rf_time);
$hash{"id"} = "futime\tfustat";

my @sampleName = ();
my %expHash = ();
my @geneListArr = ();
open(my $rf_exp, "<", $expFile) or die "Cannot open $expFile: $!";
while (my $line = <$rf_exp>) {
    chomp($line);
    my @arr = split(/\t/, $line);
    if ($. == 1) {
        @sampleName = @arr;
    } else {
        my $geneName = shift @arr;
        if (($geneFile eq 'all') || (exists $geneHash{$geneName})) {
            push(@geneListArr, $geneName);
            for (my $i = 0; $i <= $
                my $sampleID = $sampleName[$i];
                if (exists $hash{$sampleID}) {
                    $expHash{$sampleID}{$geneName} = $arr[$i];
                }
            }
        }
    }
}
close($rf_exp);

open(my $wf, ">", "clinicalExp.txt") or die "Cannot open clinicalExp.txt: $!";
print $wf "id\t" . $hash{'id'} . "\t" . join("\t", @geneListArr) . "\n";
foreach my $key (keys %expHash) {
    my $flag = 0;
    if (($sampleFile eq 'all') || (exists $sampleHash{$key})) {
        $flag = 1;
    }
    if ($flag == 1) {
        print $wf $key . "\t" . $hash{$key};
        foreach my $gene (@geneListArr) {
            print $wf "\t" . $expHash{$key}{$gene};
        }
        print $wf "\n";
    }
}
close($wf);