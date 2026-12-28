% Fourth-Order Runge-Kutta Method
% Numerical Simulation and Error Analysis
% Mathematical Modelling and Scientific Computing

clear;
clc;
close all;

% Define differential equation
f = @(t,y) -y;

% Initial conditions
t0 = 0;
tf = 10;
h = 0.1;
t = t0:h:tf;

y = zeros(size(t));
y(1) = 1;

% Fourth-order Runge-Kutta method
for i = 1:length(t)-1

    k1 = f(t(i),y(i));

    k2 = f(t(i)+h/2,y(i)+h*k1/2);

    k3 = f(t(i)+h/2,y(i)+h*k2/2);

    k4 = f(t(i)+h,y(i)+h*k3);

    y(i+1) = y(i)+(h/6)*(k1+2*k2+2*k3+k4);

end

% Exact solution
y_exact = exp(-t);

% Absolute error
error_abs = abs(y_exact-y);

% Numerical and analytical solutions
figure;

subplot(2,1,1);

plot(t,y_exact,'b-','LineWidth',2);
hold on;

plot(t,y,'r--','LineWidth',1.5);

xlabel('Time');
ylabel('y(t)');
title('Numerical and Analytical Solutions');
legend('Exact Solution','RK4 Solution');
grid on;

% Error analysis
subplot(2,1,2);

plot(t,error_abs,'k-','LineWidth',2);

xlabel('Time');
ylabel('Absolute Error');
title('Absolute Error of the RK4 Method');
grid on;

% Display maximum error
fprintf('Maximum Absolute Error: %.10e\n', ...
    max(error_abs));

% Export figure
exportgraphics(gcf,'RK4_Results.png', ...
    'Resolution',300);
