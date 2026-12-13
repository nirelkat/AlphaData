function WM = WeightedMean(x)
I = ~isnan(x);
x = x(I);
x = sort(x);
pairWiseMean = (x(1:end-1)+x(2:end))/2;
weights = 1./(x(2:end) - x(1:end-1));
weights(weights == Inf) = 200;
WM = sum(pairWiseMean.*weights)/sum(weights);
end
