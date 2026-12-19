"""Same sealed entry for another fragment test. No packaged product provided."""
import run
def fragments(batch):
    folder=run.P/batch
    return run.get(folder/'cases.json'),run.get(folder/'variants.json')
run.load=fragments
if __name__=='__main__':run.main('access')
