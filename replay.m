% Regenerate the plain-type cells of Tables 1, 5 and 9 of Deshpande et al. (2009), NeuroImage
% 49(3):1991-2000, from MATLAB's legacy generator rand('state', 0), and compare them with
% tables_1_to_12.csv.
% MATLAB: runs the generator itself and checks it against matlab_v5_rand_state0_draws.txt.
% GNU Octave has no MATLAB 5 generator (rand('state', 0) there is a different generator), so
% under Octave the draws are read from that file (exported from MATLAB R2026b with
% rand('state', 0); rand(973, 1)). The recipe below is identical in both.

fileu = load('matlab_v5_rand_state0_draws.txt');
if exist('OCTAVE_VERSION', 'builtin')
  u = fileu;
else
  rand('state', 0);
  u = rand(973, 1);
  if max(abs(u - fileu)) > 0, error('generator differs from matlab_v5_rand_state0_draws.txt'); end
end

% the recipe: one draw, then three 18 x 18 matrices (rand(18) fills column by column)
gc   = 1.13 * reshape(u(2:325),   18, 18);   % Table 1, draws 1-324
fc   = 0.30 * reshape(u(326:649), 18, 18);   % Table 5, draws 325-648
cpgc = 0.10 * reshape(u(650:973), 18, 18);   % Table 9, draws 649-972
G = {gc, [], [], [], fc, [], [], [], cpgc};

% Table 5, row L PF: three plain-type cells that do not reproduce (row, column)
not_claimed = [1 13; 1 16; 1 17];

fid = fopen('tables_1_to_12.csv');
fgetl(fid);
C = textscan(fid, '%f %s %f %s %f %s %s %f', 'Delimiter', ',');
fclose(fid);
tab = C{1}; row = C{3}; col = C{5}; printed = C{7}; bold = C{8};

nok = zeros(1, 9); ntot = zeros(1, 9);
for k = 1:numel(tab)
  t = tab(k);
  if ~any(t == [1 5 9]) || bold(k) == 1 || row(k) == col(k), continue; end
  if t == 5 && any(ismember(not_claimed, [row(k) col(k)], 'rows')), continue; end
  g = G{t}(row(k), col(k));
  ntot(t) = ntot(t) + 1;
  nok(t) = nok(t) + strcmp(sprintf('%.2f', g), sprintf('%.2f', str2double(printed{k})));
end
for t = [1 5 9]
  printf('Table %d: %d of %d claimed plain-type off-diagonal cells reproduced\n', t, nok(t), ntot(t));
end
printf('\n%d of %d claimed cells reproduced.\n', sum(nok), sum(ntot));
if sum(nok) ~= sum(ntot), exit(1); end
