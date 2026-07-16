#############################################################
########## General settings
#############################################################

lowPF_pt_bins = [5.0, 5.5, 6.0, 6.5, 7.0, 7.5,
                 8.0, 8.5, 9.0, 9.5, 10.0]

lowPF_wp80_thr = [
    [0.8240309000015261, 1.0457481145858765, 1.220597505569458,
     1.4119329690933229, 1.5470868825912476, 1.7187470436096193,
     1.865126442909241, 1.9417376518249512, 2.066940450668335,
     2.1022130966186525],

    [0.4687891542911529, 0.6757073402404785, 0.899145781993866,
     1.0545408964157108, 1.2257816553115846, 1.365074110031128,
     1.460029125213623, 1.5352815866470337, 1.5512877225875854,
     1.5759215354919434],

    [0.43907737731933594, 0.6411937952041626, 0.8273009657859803,
     1.0204386711120605, 1.1234918355941772, 1.2437438726425172,
     1.292092037200928, 1.3617342948913573, 1.383404016494751,
     1.441178560256958]
]

lowPF_wp90_thr = [
    [-0.044929320365190185, 0.16747363656759262, 0.38075245916843414,
     0.5382871150970461, 0.6436159133911133, 0.8028830170631409,
     0.9827305734157563, 1.052603077888489, 1.1439979791641235,
     1.1670939326286316],

    [-0.4981869280338288, -0.33042967319488525, -0.12765983790159222,
     0.0638084650039673, 0.21126892864704133, 0.3241249918937683,
     0.38504287004470833, 0.4703656226396561, 0.4527015089988709,
     0.505329215526581],

    [-0.7069553732872009, -0.4791363149881363, -0.32657472491264344,
     -0.1310904324054718, -0.03793908469378944, 0.07425905168056497,
     0.08179673850536355, 0.21112188398838053, 0.19825468212366104,
     0.26864394545555115]
]

eta_cuts = [
    "abs(el_sc_eta)<0.8",
    "abs(el_sc_eta)>=0.8 && abs(el_sc_eta)<1.479",
    "abs(el_sc_eta)>=1.479 && abs(el_sc_eta)<2.5"
]

cuts = []

for ieta in range(3):
    for ipt in range(len(lowPF_pt_bins)-1):
        ptmin = lowPF_pt_bins[ipt]
        ptmax = lowPF_pt_bins[ipt+1]
        thr   = lowPF_wp90_thr[ieta][ipt]

        cuts.append(
            "(%s && el_pt>=%f && el_pt<%f && el_noIsoMVA_RunIIIcustom>%f)"
            % (eta_cuts[ieta], ptmin, ptmax, thr)
        )
# flag to be Tested
# cutpass80 = '(( abs(probe_sc_eta) < 0.8 && probe_Ele_nonTrigMVA > %f ) ||  ( abs(probe_sc_eta) > 0.8 && abs(probe_sc_eta) < 1.479&& probe_Ele_nonTrigMVA > %f ) || ( abs(probe_sc_eta) > 1.479 && probe_Ele_nonTrigMVA > %f ) )' % (0.967083,0.929117,0.726311)
# cutpass90 = '(( abs(probe_sc_eta) < 0.8 && probe_Ele_nonTrigMVA > %f ) ||  ( abs(probe_sc_eta) > 0.8 && abs(probe_sc_eta) < 1.479&& probe_Ele_nonTrigMVA > %f ) || ( abs(probe_sc_eta) > 1.479 && probe_Ele_nonTrigMVA > %f ) )' % (0.913286,0.805013,0.358969)

cutpass80 = "(" + " || ".join(cuts) + ")"
# flag to be Tested
flags = {
    'cut90' : cutpass80,
    'passingCutBasedVeto94XV2'    : '(passingCutBasedVeto94XV2   == 1)',
    'passingCutBasedLoose94XV2'   : '(passingCutBasedLoose94XV2  == 1)',
    'passingCutBasedMedium94XV2'  : '(passingCutBasedMedium94XV2 == 1)',
    'passingCutBasedTight94XV2'   : '(passingCutBasedTight94XV2  == 1)',
    'passingMVA94Xwp80isoV2' : '(passingMVA94Xwp80isoV2 == 1)',
    'passingMVA94Xwp90isoV2' : '(passingMVA94Xwp90isoV2 == 1)',
    'passingMVA122Xwp80isoV1' : '(passingMVA122Xwp80isoV1 == 1)',
    'passingMVA122Xwp90isoV1' : '(passingMVA122Xwp90isoV1 == 1)',
    'passingMVA122Xwp80noisoV1' : '(passingMVA122Xwp80noisoV1 == 1)',
    'passingMVA122Xwp90noisoV1' : '(passingMVA122Xwp90noisoV1 == 1)',
    'passingMVA94Xwp80noisoV2' : '(passingMVA94Xwp80noisoV2 == 1)',
    'passingMVA94Xwp90noisoV2' : '(passingMVA94Xwp90noisoV2 == 1)',
    'passingMVA94XwpLisoV2'    : '(passingMVA94XwpLisoV2 == 1)',
    'passingMVA94XwpLnoisoV2'  : '(passingMVA94XwpLnoisoV2 == 1)',
    'passingMVA94XwpHZZisoV2'  : '(passingMVA94XwpHZZisoV2 == 1)',
    }

baseOutDir = 'results/Run32023preBPix_mva90_jpsijuly13_bin48_analytic_test/tnpEleID/'

#############################################################
########## samples definition  - preparing the samples
#############################################################
### samples are defined in etc/inputs/tnpSampleDef.py
### not: you can setup another sampleDef File in inputs
import etc.inputs.tnpSampleDef as tnpSamples
tnpTreeDir = 'tnpEleIDs'

samplesDef = {
    'data'   : tnpSamples.Run3PreBpixjpsi['data_Run3C'].clone(),
    'mcNom'  : tnpSamples.Run3PreBpixjpsi['JPSI_madgraphprebpix'].clone(),
    #'mcAlt'  : tnpSamples.Run3['DY_amcatnloext'].clone(),
    'tagSel' : tnpSamples.Run3PreBpixjpsi['JPSI_madgraphprebpix'].clone(),
}

## can add data sample easily
# samplesDef['data'].add_sample( tnpSamples.Run3PostBpix['data_Run3D'] )
# samplesDef['data'].add_sample( tnpSamples.Run3['data_Run3D'] )
# samplesDef['data'].add_sample( tnpSamples.Run3['data_Run3E'] )
# samplesDef['data'].add_sample( tnpSamples.Run3['data_Run3F'] )
# samplesDef['data'].add_sample( tnpSamples.Run3['data_Run3G'] )

## some sample-based cuts... general cuts defined here after
## require mcTruth on MC DY samples and additional cuts
## all the samples MUST have different names (i.e. sample.name must be different for all)
## if you need to use 2 times the same sample, then rename the second one
#samplesDef['data'  ].set_cut('run >= 273726')
samplesDef['data' ].set_tnpTree(tnpTreeDir)
if not samplesDef['mcNom' ] is None: samplesDef['mcNom' ].set_tnpTree(tnpTreeDir)
#if not samplesDef['mcAlt' ] is None: samplesDef['mcAlt' ].set_tnpTree(tnpTreeDir)
if not samplesDef['tagSel'] is None: samplesDef['tagSel'].set_tnpTree(tnpTreeDir)

if not samplesDef['mcNom' ] is None: samplesDef['mcNom' ].set_mcTruth()
#if not samplesDef['mcAlt' ] is None: samplesDef['mcAlt' ].set_mcTruth()
if not samplesDef['tagSel'] is None: samplesDef['tagSel'].set_mcTruth()
if not samplesDef['tagSel'] is None:
    samplesDef['tagSel'].rename('mcAltSel_DY_madgraph')
    samplesDef['tagSel'].set_cut('tag_Ele_pt > 5') #canceled non trig MVA cut


## set MC weight, can use several pileup rw for different data taking periods
# weightName = 'weights_data_Run2022EFG.totWeight'
# weightName = 'fitter_tree.totWeight'
# weightName = 'weights_data_Run2023D.totWeight'
# if not samplesDef['mcNom' ] is None: samplesDef['mcNom' ].set_weight(weightName)
#if not samplesDef['mcAlt' ] is None: samplesDef['mcAlt' ].set_weight(weightName)
# if not samplesDef['tagSel'] is None: samplesDef['tagSel'].set_weight(weightName)
# if not samplesDef['mcNom' ] is None: samplesDef['mcNom' ].set_puTree('/eos/user/b/bbhagyas/jpsiPU.root')
#if not samplesDef['mcAlt' ] is None: samplesDef['mcAlt' ].set_puTree('/eos/cms/store/group/phys_egamma/ec/nkasarag/EGM_comm/TnP_samples/2022/sim/DY_LO/puTree/mcRun3_130X_2022_realistic_postEE_LO_ele.pu.puTree.root') /eos/cms/store/group/phys_egamma/ec/tnpTuples/Prompt2023/pileupReweightingFiles/postBPIX/DY_madgraph_ele.pu.puTree.root
# if not samplesDef['tagSel'] is None: samplesDef['tagSel'].set_puTree('/eos/user/b/bbhagyas/jpsiPU.root')

#############################################################
########## bining definition  [can be nD bining]
#############################################################
biningDef = [
   { 'var' : 'el_sc_eta' , 'type': 'float', 'bins': [-1.4442, -0.8, 0.0, 0.8, 1.4442] },
   { 'var' : 'el_pt' , 'type': 'float', 'bins': [5,10,20] },
]

#############################################################
########## Cuts definition for all samples
#############################################################
### cut

# dphi = "(abs(tag_Ele_phi - el_phi) > 3.14159265359 ? 2*3.14159265359 - abs(tag_Ele_phi - el_phi) : abs(tag_Ele_phi - el_phi))"
# mtExpr = "sqrt(2*tag_Ele_pt*el_pt*(1 - cos(%s)))" % dphi

cutBase   = 'tag_Ele_pt > 5 && abs(tag_sc_eta) < 2.17 && el_q*tag_Ele_q < 0 '
# cutBase = cutBase + " && " + mtExpr + " > 60"

additionalCuts = { 
    0 : 'tag_Ele_noIso122X > 0.92 ',
    1 : 'tag_Ele_noIso122X > 0.92 ',
    2 : 'tag_Ele_noIso122X > 0.92 ',
    3 : 'tag_Ele_noIso122X > 0.92 '
    # 4 : 'tag_Ele_custommva > 0.90 ',
    # 5 : 'tag_Ele_custommva > 0.90 ',
    # 6 : 'tag_Ele_custommva > 0.90 ',
    # 7 : 'tag_Ele_custommva > 0.90 '
    # 8 : 'tag_Ele_noIso122X > 0.90 ',
    # 9 : 'tag_Ele_noIso122X > 0.90 '
}
# for k in additionalCuts:
#     additionalCuts[k] += " && mt < 45 "
#### or remove any additional cut (default) tag_Ele_Iso122X tag_Ele_noIsoMVA_RunIIIWinter22 #event_met_pfmet < 45
# additionalCuts = None

#############################################################
########## fitting params to tune fit by hand if necessary
#############################################################
# tnpParNomFit = [
#     "meanP[0,-0.01,0.01]","sigmaP[0.03,0.01,0.08]",
#     "meanF[0,-0.01,0.01]","sigmaF[0.04,0.01,0.10]",
#     "acmsP[2.5,2.0,4.0]","betaP[0.1,0.01,1.0]","gammaP[0.1,0,2]","peakP[3.096]",
#     "acmsF[2.5,2.0,4.0]","betaF[0.1,0.01,1.0]","gammaF[0.1,0,2]","peakF[3.096]",
#     ]

##Voigtian
#a 
# tnpParNomFit = [
#     "meanP[3.096, 3.05, 3.15]",   # absolute mass, starts at data peak
#     "sigmaP[0.03, 0.005, 0.08]",
#     "widthP[0.0929]",              # fix natural width to PDG value
#     "meanF[3.096, 3.05, 3.15]",
#     "sigmaF[0.05, 0.005, 0.10]",
#     "widthF[0.0929]",
#     "acmsP[2.5, 2.0, 4.0]",
#     "betaP[0.1, 0.01, 1.0]",
#     "gammaP[0.1, 0, 2]",
#     "peakP[3.096]",
#     "acmsF[2.5, 2.0, 4.0]",
#     "betaF[0.1, 0.01, 1.0]",
#     "gammaF[0.1, 0, 2]",
#     "peakF[3.096]",
# ]
#b
# tnpParNomFit = [

# "meanP[0,-0.01,0.01]",
# "sigmaP[0.03,0.03,0.08]",
# "widthP[0.001,0,0.01]",

# "meanF[0,-0.01,0.01]",
# "sigmaF[0.05,0.04,0.10]",
# "widthF[0.001,0,0.01]",

# "acmsP[2.5,2.0,4.0]",
# "betaP[0.1,0.01,1.0]",
# "gammaP[0.1,0,2]",
# "peakP[3.096]",

# "acmsF[2.5,2.0,4.0]",
# "betaF[0.1,0.01,1.0]",
# "gammaF[0.1,0,2]",
# "peakF[3.096]",
# ]

#CBShape
tnpParNomFit = [
    "meanP[3.075, 3.05, 3.15]",
    "sigmaP[0.03, 0.005, 0.06]",
    "alphaP[1.5, 0.5, 5.0]",    # controls where tail starts; higher = less tail
    "nP[2.0, 0.5, 10.0]",       # controls tail steepness; lower = steeper falloff
    "meanF[3.075, 3.05, 3.15]",
    "sigmaF[0.04, 0.005, 0.08]",
    "alphaF[1.5, 0.5, 5.0]",
    "nF[2.0, 0.5, 10.0]",
    "acmsP[2.5, 2.0, 5.0]",
    "betaP[0.1, 0.001, 0.5]",
    "gammaP[0.1, 0.0, 0.5]",
    "peakP[3.075]",
    "acmsF[2.5, 2.0, 5.0]",
    "betaF[0.1, 0.001, 0.5]",
    "gammaF[0.1, 0.0, 0.5]",
    "peakF[3.075]",
]
# tnpParNomFit = [

# # PASS

# "meanP[0,-0.01,0.01]",

# "sigmaP[0.02,0.005,0.08]",

# "sigmaP2[0.04,0.02,0.08]",

# "fracP[0.8,0.0,1.0]",


# # FAIL

# "meanF[0,-0.01,0.01]",

# "sigmaF[0.03,0.005,0.10]",

# "sigmaF2[0.07,0.01,0.30]",

# "fracF[0.8,0.0,1.0]",


# # Background

# "acmsP[2.5,2.0,4.0]",

# "betaP[0.1,0.01,1.0]",

# "gammaP[0.1,0,2]",

# "peakP[3.096]",


# "acmsF[2.5,2.0,4.0]",

# "betaF[0.1,0.01,1.0]",

# "gammaF[0.1,0,2]",

# "peakF[3.096]",tnpParAltSigFit

# ]

##DoubleCB
# tnpParNomFit = [

# "meanP[0,-0.01,0.01]",
# "sigmaP[0.03,0.01,0.08]",

# "alphaLP[1.5,0.1,5]",
# "nLP[3,0.5,20]",

# "alphaRP[2.0,0.1,5]",
# "nRP[3,0.5,20]",


# "meanF[0,-0.01,0.01]",
# "sigmaF[0.04,0.01,0.10]",

# "alphaLF[1.5,0.1,5]",
# "nLF[3,0.5,20]",

# "alphaRF[2.0,0.1,5]",
# "nRF[3,0.5,20]",


# "acmsP[2.5,2.0,4.0]",
# "betaP[0.1,0.01,1.0]",
# "gammaP[0.1,0,2]",
# "peakP[3.096]",

# "acmsF[2.5,2.0,4.0]",
# "betaF[0.1,0.01,1.0]",
# "gammaF[0.1,0,2]",
# "peakF[3.096]"
# ]

##Doublevoigt
# tnpParNomFit = [

# "meanP[0,-0.01,0.01]",

# "sigmaP1[0.02,0.005,0.1]",
# "widthP1[9.3e-5]",

# "sigmaP2[0.05,0.01,0.2]",
# "widthP2[9.3e-5]",

# "fracP[0.8,0,1]",


# "meanF[0,-0.01,0.01]",

# "sigmaF1[0.02,0.005,0.1]",
# "widthF1[9.3e-5]",

# "sigmaF2[0.05,0.01,0.2]",
# "widthF2[9.3e-5]",

# "fracF[0.8,0,1]",

# ]


tnpParAltSigFit = [
    "meanP[0,-0.02,0.02]",
    "sigmaP[0.04,0.01,0.10]",
    "alphaP[2.0,1.0,5.0]",
    "nP[3,0.5,20]",
    "sigmaP_2[0.08,0.02,0.20]",
    "sosP[0.01,0.0,0.05]",

    "meanF[0,-0.02,0.02]",
    "sigmaF[0.05,0.01,0.15]",
    "alphaF[2.0,1.0,5.0]",
    "nF[3,0.5,20]",
    "sigmaF_2[0.10,0.02,0.25]",
    "sosF[0.01,0.0,0.05]",

    "acmsP[2.0,0.5,5.0]",
    "betaP[0.08,0.001,0.5]",
    "gammaP[0.05,0.0,1.0]",
    "peakP[3.096]",

    "acmsF[2.0,0.5,5.0]",
    "betaF[0.08,0.001,0.5]",
    "gammaF[0.05,0.0,1.0]",
    "peakF[3.096]",
]

tnpParAltSigFit_addGaus = [

    "meanP[0,-0.02,0.02]",
    "sigmaP[0.04,0.01,0.10]",
    "alphaP[2.0,1.0,5.0]",
    "nP[3,0.5,20]",
    "sigmaP_2[0.08,0.02,0.20]",
    "sosP[0.01,0.0,0.05]",

    "meanF[0,-0.02,0.02]",
    "sigmaF[0.05,0.01,0.15]",
    "alphaF[2.0,1.0,5.0]",
    "nF[3,0.5,20]",
    "sigmaF_2[0.10,0.02,0.25]",
    "sosF[0.01,0.0,0.05]",

    # Extra Gaussian component
    "meanGF[3.096,3.0,3.2]",
    "sigmaGF[0.15,0.03,0.50]",

    # Background
    "acmsP[2.0,0.5,5.0]",
    "betaP[0.08,0.001,0.5]",
    "gammaP[0.05,0.0,1.0]",
    "peakP[3.096]",

    "acmsF[2.0,0.5,5.0]",
    "betaF[0.08,0.001,0.5]",
    "gammaF[0.05,0.0,1.0]",
    "peakF[3.096]",
]
         
# tnpParAltBkgFit = [
#     "meanP[0,-0.01,0.01]",
#     "sigmaP[0.04,0.01,0.10]",

#     "meanF[0,-0.01,0.01]",
#     "sigmaF[0.05,0.01,0.12]",

#     "alphaP[-1,-5,0]",
#     "alphaF[-1,-5,0]",
# ]
#voigtian
 
# tnpParAltBkgFit = [
#     "meanP[3.096, 3.08, 3.15]",
#     "sigmaP[0.025, 0.005, 0.05]",
#     "widthP[0.0980]",
#     "meanF[3.096, 3.08, 3.15]",
#     "sigmaF[0.035, 0.005, 0.06]",
#     "widthF[0.0980]",
    
#     "alphaP[-2.0, -10.0, -0.1]",
#     "alphaF[-2.0, -10.0, -0.1]",
# ]


#-2.0, -10.0, -0.1
#0.0929
#dgaussian
tnpParAltBkgFit = [
    "meanP[3.075, 3.05, 3.15]",
    "sigmaP[0.03, 0.005, 0.05]",  
    "widthP[0.0929]",
    "meanF[3.075, 3.05, 3.15]",
    "sigmaF[0.04, 0.005, 0.07]", 
    "widthF[0.0929]",
    "c0P[0.0, -1.0, 1.0]",
    "c1P[0.0, -1.0, 1.0]",
    "c0F[0.0, -1.0, 1.0]",
    "c1F[0.0, -1.0, 1.0]",
]
# tnpParAltSigBkgFit = [

#     # Signal pass
#     "meanP[0,-0.02,0.02]",
#     "sigmaP[0.035,0.01,0.08]",
#     "alphaP[2.0,0.5,5.0]",
#     "nP[3,0.5,20]",
#     "sigmaP_2[0.07,0.02,0.20]",
#     "sosP[0.01,0.0,0.05]",

#     # Signal fail
#     "meanF[0,-0.02,0.02]",
#     "sigmaF[0.045,0.01,0.12]",
#     "alphaF[2.0,0.5,5.0]",
#     "nF[3,0.5,20]",
#     "sigmaF_2[0.09,0.02,0.25]",
#     "sosF[0.01,0.0,0.05]",

#     # Tail direction
#     "tailLeft[1]",

#     # Exponential backgrounds
#     "alphaP_2[-1,-10,0]",
#     "alphaF_2[-1,-10,0]",
# ]

tnpParAltSigBkgFit = [
    "meanP[3.075, 3.05, 3.15]",
    "sigmaP[0.03, 0.005, 0.06]",
    "alphaP[1.5, 0.5, 5.0]",
    "nP[2.0, 0.5, 10.0]",
    "meanF[3.075, 3.05, 3.15]",
    "sigmaF[0.04, 0.005, 0.08]",
    "alphaF[1.5, 0.5, 5.0]",
    "nF[2.0, 0.5, 10.0]",
    "alphaP_2[-1.0, -10.0, 0.0]",
    "alphaF_2[-1.0, -10.0, 0.0]",
]