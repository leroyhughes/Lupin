from rfdetr import RFDETRSmall


def main():
    model = RFDETRSmall()
    model.train(
        dataset_dir="datasets/sard",
        epochs=20,
        batch_size="auto",
        lr=1e-4,
        output_dir="runs/sard_v1",
        #resume="runs/sard_v1/last.ckpt",
    )


if __name__ == "__main__":
    main()