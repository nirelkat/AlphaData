function [average, Median, WM, sigma, APD, h0, p_normal] = statisticalData(x, parameterName)
average = mean(x,"omitnan");
Median = median(x,"omitnan");
WM = WeightedMean(x);
sigma = std(x,"omitnan");
APD = AbsolutePairwiseDifference(x);
I = (x > WM+3*APD) | (x < WM-3*APD);
range = 1:length(x);
figure; hold on
plot(x, '.b', 'MarkerSize', 15)
plot(range(I), x(I), '.r', 'MarkerSize', 15)
plot(1:length(x), average*ones(size(x)), '--')
plot(1:length(x), WM*ones(size(x)), '--')
legend('data', 'mean', 'WM')
title([parameterName, ' average = ', num2str(round(average,2)), ', ', parameterName, ' WM = ', num2str(round(WM,2))])
figure
histogram(x, 'BinWidth',0.5)
title(parameterName)
[h0, p_normal] = kstest((x - WM)/APD);
figure
cdfplot(x)
hold on
x_values = linspace(min(x),max(x));
plot(x_values,normcdf((x_values-WM)/APD,0,1),'r-')
legend('Empirical CDF','Standard Normal CDF','Location','best')
title(parameterName)
end
