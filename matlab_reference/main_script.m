clear
close all
clc
loadExcel
test.p1 = 70 + randn(size(test.p1)); % to be removed
% test.p1(4) = 77;
clock = test.p1;
p70 = test.p2;
[average, Median, WM, sigma, APD] = statisticalData(clock, 'clock')
% [average, Median, WM, sigma, APD] = statisticalData(p70, 'p70')
