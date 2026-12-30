# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ExpandClusterNodesRequestBody:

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
        'node_num': 'int'
    }

    attribute_map = {
        'instance_type': 'instance_type',
        'node_num': 'node_num'
    }

    def __init__(self, instance_type=None, node_num=None):
        r"""ExpandClusterNodesRequestBody

        The model defined in huaweicloud sdk

        :param instance_type: **参数解释**：扩容的节点类型。 **约束限制**：不涉及 **取值范围**： - frontend：Doris、StarRocks的FE节点 - backend：Doris、StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - hmaster：HBase的HMaster节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及
        :type instance_type: str
        :param node_num: **参数解释**：扩容后该组件类型的节点总数，不是本次新增的数量。 **约束限制**：不涉及 **取值范围**：1-100，必须大于当前节点数，否则请求会被拒绝。上限由引擎决定：HBase不超过100。ClickHouse的server节点不超过账号配额允许的节点数上限。Doris与StarRocks的FE、BE分别不超过各自账号配额允许的节点数上限。Doris与StarRocks的FE节点数必须为奇数。 **默认取值**：不涉及
        :type node_num: int
        """
        
        

        self._instance_type = None
        self._node_num = None
        self.discriminator = None

        self.instance_type = instance_type
        self.node_num = node_num

    @property
    def instance_type(self):
        r"""Gets the instance_type of this ExpandClusterNodesRequestBody.

        **参数解释**：扩容的节点类型。 **约束限制**：不涉及 **取值范围**： - frontend：Doris、StarRocks的FE节点 - backend：Doris、StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - hmaster：HBase的HMaster节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及

        :return: The instance_type of this ExpandClusterNodesRequestBody.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this ExpandClusterNodesRequestBody.

        **参数解释**：扩容的节点类型。 **约束限制**：不涉及 **取值范围**： - frontend：Doris、StarRocks的FE节点 - backend：Doris、StarRocks的BE节点 - regionserver：HBase的RegionServer节点 - hmaster：HBase的HMaster节点 - server：ClickHouse的Server节点 - zookeeper：ClickHouse的ZooKeeper节点  **默认取值**：不涉及

        :param instance_type: The instance_type of this ExpandClusterNodesRequestBody.
        :type instance_type: str
        """
        self._instance_type = instance_type

    @property
    def node_num(self):
        r"""Gets the node_num of this ExpandClusterNodesRequestBody.

        **参数解释**：扩容后该组件类型的节点总数，不是本次新增的数量。 **约束限制**：不涉及 **取值范围**：1-100，必须大于当前节点数，否则请求会被拒绝。上限由引擎决定：HBase不超过100。ClickHouse的server节点不超过账号配额允许的节点数上限。Doris与StarRocks的FE、BE分别不超过各自账号配额允许的节点数上限。Doris与StarRocks的FE节点数必须为奇数。 **默认取值**：不涉及

        :return: The node_num of this ExpandClusterNodesRequestBody.
        :rtype: int
        """
        return self._node_num

    @node_num.setter
    def node_num(self, node_num):
        r"""Sets the node_num of this ExpandClusterNodesRequestBody.

        **参数解释**：扩容后该组件类型的节点总数，不是本次新增的数量。 **约束限制**：不涉及 **取值范围**：1-100，必须大于当前节点数，否则请求会被拒绝。上限由引擎决定：HBase不超过100。ClickHouse的server节点不超过账号配额允许的节点数上限。Doris与StarRocks的FE、BE分别不超过各自账号配额允许的节点数上限。Doris与StarRocks的FE节点数必须为奇数。 **默认取值**：不涉及

        :param node_num: The node_num of this ExpandClusterNodesRequestBody.
        :type node_num: int
        """
        self._node_num = node_num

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
        if not isinstance(other, ExpandClusterNodesRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
