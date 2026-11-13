import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.FileSystem;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.SequenceFile;

import org.apache.mahout.math.DenseVector;
import org.apache.mahout.math.VectorWritable;

public class KMeansDataConverter {

    public static void main(String[] args) throws IOException {

        String inputFile = "dataset/kmeans_scaled.csv";
        Path outputPath = new Path("/cybersecurity/kmeans/input/vectors.seq");

        Configuration conf = new Configuration();
        FileSystem fs = FileSystem.get(conf);

        if (fs.exists(outputPath)) {
            fs.delete(outputPath, true);
        }

        fs.mkdirs(outputPath.getParent());

        int count = 0;

        try (
            BufferedReader reader = new BufferedReader(new FileReader(inputFile));
            SequenceFile.Writer writer = SequenceFile.createWriter(
                conf,
                SequenceFile.Writer.file(outputPath),
                SequenceFile.Writer.keyClass(IntWritable.class),
                SequenceFile.Writer.valueClass(VectorWritable.class)
            )
        ) {
            String line;

            while ((line = reader.readLine()) != null) {

                String[] values = line.split(",");

                if (values.length != 5) {
                    continue;
                }

                double[] features = new double[5];

                for (int i = 0; i < 5; i++) {
                    features[i] = Double.parseDouble(values[i]);
                }

                DenseVector vector = new DenseVector(features);

                writer.append(
                    new IntWritable(count),
                    new VectorWritable(vector)
                );

                count++;
            }
        }

        System.out.println("SequenceFile created successfully!");
        System.out.println("Total vectors: " + count);
        System.out.println("HDFS output: " + outputPath);
    }
}
