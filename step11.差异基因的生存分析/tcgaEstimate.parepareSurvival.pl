use strict;
use warnings;
use utf8;


use open ':std', ':encoding(UTF-8)';
use open IN => ':encoding(UTF-8)';
use open OUT => ':encoding(UTF-8)';


my $followFile = 'time.txt';
my $expFile = 'clinicalExp.txt';
my $geneFile = 'intersectGenes.txt';


unless (-f $followFile) {
    die "$followFile does not exist!\n";
}


my %geneHash;
if ($geneFile ne 'all') {
    open(my $rf, '<', $geneFile) or die "Cannot open $geneFile: $!";
    while (my $line = <$rf>) {
        next if $. == 1;
        chomp $line;
        my @arr = split /\t/, $line;
        $geneHash{$arr[0]} = $arr[1];
    }
    close $rf;
}


my %followData;
open(my $rf, '<', $followFile) or die "Cannot open $followFile: $!";
while (my $line = <$rf>) {
    chomp $line;
    my @data = split /\t/, $line;
    my $sampleName = $data[0];
    $followData{$sampleName} = {futime => $data[1], fustat => $data[2]};
}
close $rf;


my %expData;
open(my $rf, '<', $expFile) or die "Cannot open $expFile: $!";
my @headers;
while (my $line = <$rf>) {
    chomp $line;
    my @data = split /,/, $line;
    if ($. == 1) {
        @headers = @data;
    } else {
        my $sampleId = $data[0];
        foreach my $i (1 .. $
            my $gene = $headers[$i];
            if (exists $geneHash{$gene}) {
                $expData{$sampleId}{$gene} = $data[$i];
            }
        }
    }
}
close $rf;


open(my $wf, '>', 'clinicalExp.txt') or die "Cannot open clinicalExp.txt: $!";


print $wf join(",", ('id', 'futime', 'fustat', map { "$_,up" } keys %geneHash)) . "\n";

foreach my $sampleId (sort keys %followData) {
    print $wf join(",", ($sampleId, $followData{$sampleId}->{futime}, $followData{$sampleId}->{fustat}));
    foreach my $gene (keys %geneHash) {
        print $wf "," . (exists $expData{$sampleId}{$gene} && $expData{$sampleId}{$gene} eq 'up' ? 1 : 0);
    }
    print $wf "\n";
}
close $wf;