import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.SequenceFile;
import org.apache.mahout.clustering.Cluster;
import org.apache.mahout.clustering.iterator.ClusterWritable;

public class InspectClusters {
    public static void main(String[] args) throws Exception {
        Configuration conf = new Configuration();

        Path path = new Path(
            "/cybersecurity/kmeans/output/clusters-2-final/part-r-00000"
        );

        try (SequenceFile.Reader reader = new SequenceFile.Reader(
                conf, SequenceFile.Reader.file(path))) {

            IntWritable key = new IntWritable();
            ClusterWritable value = new ClusterWritable();

            while (reader.next(key, value)) {
                Cluster cluster = value.getValue();

                System.out.println("Cluster ID: " + cluster.getId());
                System.out.println("Center: " + cluster.getCenter());
                System.out.println("Radius: " + cluster.getRadius());
                System.out.println("--------------------------------");
            }
        }
    }
}
