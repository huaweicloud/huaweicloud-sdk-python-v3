# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ExpandClusterDiskRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_type': 'str',
        'disk_size': 'int'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'disk_size': 'disk_size'
    }

    def __init__(self, instance_type=None, disk_size=None):
        r"""ExpandClusterDiskRequestBody

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**：扩容磁盘的节点类型。 **约束限制**：HBase集群仅regionserver支持磁盘容量扩容，hmaster不支持。 **取值范围**： - frontend：Doris与StarRocks的FE节点 - backend：Doris与StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及
        :type instance_type: str
        :param disk_size: **参数解释**：扩容后的单盘容量，单位GB。 **约束限制**：必须大于当前单盘容量，且必须为100的整数倍（已开启增加磁盘能力的集群为10的整数倍）。 **取值范围**：1-30000，实际取值受上述引擎与节点类型约束。上限按节点类型区分：frontend不超过2000GB。ClickHouse的zookeeper不超过1000GB。HBase的regionserver不超过30000GB。Doris的backend、StarRocks的backend、ClickHouse的server不超过账号对应的配额上限。 **默认取值**：不涉及
        :type disk_size: int
        """
        
        

        self._instance_type = None
        self._disk_size = None
        self.discriminator = None

        self.instance_type = instance_type
        self.disk_size = disk_size

    @property
    def instance_type(self):
        r"""Gets the instance_type of this ExpandClusterDiskRequestBody.

        **参数解释**：扩容磁盘的节点类型。 **约束限制**：HBase集群仅regionserver支持磁盘容量扩容，hmaster不支持。 **取值范围**： - frontend：Doris与StarRocks的FE节点 - backend：Doris与StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及

        :return: The instance_type of this ExpandClusterDiskRequestBody.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this ExpandClusterDiskRequestBody.

        **参数解释**：扩容磁盘的节点类型。 **约束限制**：HBase集群仅regionserver支持磁盘容量扩容，hmaster不支持。 **取值范围**： - frontend：Doris与StarRocks的FE节点 - backend：Doris与StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及

        :param instance_type: The instance_type of this ExpandClusterDiskRequestBody.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def disk_size(self):
        r"""Gets the disk_size of this ExpandClusterDiskRequestBody.

        **参数解释**：扩容后的单盘容量，单位GB。 **约束限制**：必须大于当前单盘容量，且必须为100的整数倍（已开启增加磁盘能力的集群为10的整数倍）。 **取值范围**：1-30000，实际取值受上述引擎与节点类型约束。上限按节点类型区分：frontend不超过2000GB。ClickHouse的zookeeper不超过1000GB。HBase的regionserver不超过30000GB。Doris的backend、StarRocks的backend、ClickHouse的server不超过账号对应的配额上限。 **默认取值**：不涉及

        :return: The disk_size of this ExpandClusterDiskRequestBody.
        :rtype: int
        """
        return self._disk_size

    @disk_size.setter
    def disk_size(self, disk_size):
        r"""Sets the disk_size of this ExpandClusterDiskRequestBody.

        **参数解释**：扩容后的单盘容量，单位GB。 **约束限制**：必须大于当前单盘容量，且必须为100的整数倍（已开启增加磁盘能力的集群为10的整数倍）。 **取值范围**：1-30000，实际取值受上述引擎与节点类型约束。上限按节点类型区分：frontend不超过2000GB。ClickHouse的zookeeper不超过1000GB。HBase的regionserver不超过30000GB。Doris的backend、StarRocks的backend、ClickHouse的server不超过账号对应的配额上限。 **默认取值**：不涉及

        :param disk_size: The disk_size of this ExpandClusterDiskRequestBody.
        :type disk_size: int
        """
        self._disk_size = disk_size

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
        if not isinstance(other, ExpandClusterDiskRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
