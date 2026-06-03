#############################################################
########## General settings
#############################################################
# flag to be Tested
cutpass80 = '(( abs(probe_sc_eta) < 0.8 && probe_Ele_nonTrigMVA > %f ) ||  ( abs(probe_sc_eta) > 0.8 && abs(probe_sc_eta) < 1.479&& probe_Ele_nonTrigMVA > %f ) || ( abs(probe_sc_eta) > 1.479 && probe_Ele_nonTrigMVA > %f ) )' % (0.967083,0.929117,0.726311)
cutpass90 = '(( abs(probe_sc_eta) < 0.8 && probe_Ele_nonTrigMVA > %f ) ||  ( abs(probe_sc_eta) > 0.8 && abs(probe_sc_eta) < 1.479&& probe_Ele_nonTrigMVA > %f ) || ( abs(probe_sc_eta) > 1.479 && probe_Ele_nonTrigMVA > %f ) )' % (0.913286,0.805013,0.358969)

# flag to be Tested
flags = {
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

baseOutDir = 'results/Run32023postBPix_MVAWP90_jpsimay27binchanged_parkingdata/tnpEleID/'

#############################################################
########## samples definition  - preparing the samples
#############################################################
### samples are defined in etc/inputs/tnpSampleDef.py
### not: you can setup another sampleDef File in inputs
import etc.inputs.tnpSampleDef as tnpSamples
tnpTreeDir = 'tnpEleIDs'

samplesDef = {
    'data'   : tnpSamples.Run3PostBpixjpsi['data_Run3D'].clone(),
    'mcNom'  : tnpSamples.Run3PostBpixjpsi['JPSI_madgraphpostbpix'].clone(),
    #'mcAlt'  : tnpSamples.Run3['DY_amcatnloext'].clone(),
    'tagSel' : tnpSamples.Run3PostBpixjpsi['JPSI_madgraphpostbpix'].clone(),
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
# if not samplesDef['mcNom' ] is None: samplesDef['mcNom' ].set_puTree('/eos/cms/store/group/phys_egamma/ec/tnpTuples/Prompt2023/pileupReweightingFiles/postBPIX/DY_madgraph_ele.pu.puTree.root')
#if not samplesDef['mcAlt' ] is None: samplesDef['mcAlt' ].set_puTree('/eos/cms/store/group/phys_egamma/ec/nkasarag/EGM_comm/TnP_samples/2022/sim/DY_LO/puTree/mcRun3_130X_2022_realistic_postEE_LO_ele.pu.puTree.root')
# if not samplesDef['tagSel'] is None: samplesDef['tagSel'].set_puTree('/eos/cms/store/group/phys_egamma/ec/tnpTuples/Prompt2023/pileupReweightingFiles/postBPIX/DY_madgraph_ele.pu.puTree.root')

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
    0 : 'tag_Ele_noIso122X > 0.90 ',
    1 : 'tag_Ele_noIso122X > 0.90 ',
    2 : 'tag_Ele_noIso122X > 0.90 ',
    3 : 'tag_Ele_noIso122X > 0.90 ',
    4 : 'tag_Ele_noIso122X > 0.90 ',
    5 : 'tag_Ele_noIso122X > 0.90 ',
    6 : 'tag_Ele_noIso122X > 0.90 ',
    7 : 'tag_Ele_noIso122X > 0.90 '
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
tnpParNomFit = [
    "meanP[0,-0.01,0.01]","sigmaP[0.03,0.01,0.08]",
    "meanF[0,-0.01,0.01]","sigmaF[0.04,0.01,0.10]",
    "acmsP[2.5,2.0,4.0]","betaP[0.1,0.01,1.0]","gammaP[0.1,0,2]","peakP[3.096]",
    "acmsF[2.5,2.0,4.0]","betaF[0.1,0.01,1.0]","gammaF[0.1,0,2]","peakF[3.096]",
    ]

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
         
tnpParAltBkgFit = [
    "meanP[0,-0.01,0.01]",
    "sigmaP[0.04,0.01,0.10]",

    "meanF[0,-0.01,0.01]",
    "sigmaF[0.05,0.01,0.12]",

    "alphaP[-1,-5,0]",
    "alphaF[-1,-5,0]",
]