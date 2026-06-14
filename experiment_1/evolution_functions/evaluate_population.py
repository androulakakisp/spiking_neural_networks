import numpy as np

def evaluate_population(pop):


    N = np.size(pop,1)
    tau = 10*ms
    duration = 1000*ms

    eqs = '''
    dv/dt = (v0-v)/tau : volt (unless refractory)
    v0 : volt
    v_thresh : volt
    tau_ref : second
    '''

    G = NeuronGroup(N, eqs, threshold='v>v_thresh', reset='v=0', refractory=tau_ref, method='exact')
    M = SpikeMonitor(G)

    # Set v0 from genome
    # Set v_thresh from genome
    # Set tau_ref from genome

    run(duration)
