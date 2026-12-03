# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ClusterNetworkInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_network_interface_count': 'int'
    }

    attribute_map = {
        'cluster_network_interface_count': 'cluster_network_interface_count'
    }

    def __init__(self, cluster_network_interface_count=None):
        r"""ClusterNetworkInfo

        The model defined in huaweicloud sdk

        :param cluster_network_interface_count: **参数解释**: 参数面网络接口数量。该参数用于描述NPU集群参数面通信的网络接口数量，影响NPU集群间的通信带宽。 **取值范围**: 0-1024。 
        :type cluster_network_interface_count: int
        """
        
        

        self._cluster_network_interface_count = None
        self.discriminator = None

        self.cluster_network_interface_count = cluster_network_interface_count

    @property
    def cluster_network_interface_count(self):
        r"""Gets the cluster_network_interface_count of this ClusterNetworkInfo.

        **参数解释**: 参数面网络接口数量。该参数用于描述NPU集群参数面通信的网络接口数量，影响NPU集群间的通信带宽。 **取值范围**: 0-1024。 

        :return: The cluster_network_interface_count of this ClusterNetworkInfo.
        :rtype: int
        """
        return self._cluster_network_interface_count

    @cluster_network_interface_count.setter
    def cluster_network_interface_count(self, cluster_network_interface_count):
        r"""Sets the cluster_network_interface_count of this ClusterNetworkInfo.

        **参数解释**: 参数面网络接口数量。该参数用于描述NPU集群参数面通信的网络接口数量，影响NPU集群间的通信带宽。 **取值范围**: 0-1024。 

        :param cluster_network_interface_count: The cluster_network_interface_count of this ClusterNetworkInfo.
        :type cluster_network_interface_count: int
        """
        self._cluster_network_interface_count = cluster_network_interface_count

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, ClusterNetworkInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
