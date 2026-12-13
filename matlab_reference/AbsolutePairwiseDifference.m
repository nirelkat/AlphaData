function APD = AbsolutePairwiseDifference(x)
    I = ~isnan(x);
    x = x(I);

    x = x(:);
    x = sort(x);
    for iElement = 1:length(x)
       y = [x(1:iElement-1);x(iElement+1:end)];
       y = abs(y-x(iElement));
       M(iElement) = median(y);
    end
    APD = 1.1926*median(M);
end
