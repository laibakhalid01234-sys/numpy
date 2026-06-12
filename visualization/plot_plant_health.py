import matplotlib.pyplot as plt
def  show_ndvi(ndvi):
    plt.figure(figsize=(8,6))
    plt.imshow(ndvi, cmap='YlGn', vmin=-1 , vmax=1)
    plt.colorbar(label='NDVI')
    plt.title("NDVI Heatmap")
    plt.xlabel("Columns")
    plt.ylabel("Rows")

    plt.show()

