# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeHealthView:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'node_id': 'str',
        'hypernode_id': 'str',
        'health_status': 'str'
    }

    attribute_map = {
        'node_id': 'node_id',
        'hypernode_id': 'hypernode_id',
        'health_status': 'health_status'
    }

    def __init__(self, node_id=None, hypernode_id=None, health_status=None):
        r"""NodeHealthView

        The model defined in huaweicloud sdk

        :param node_id: **参数解释**: 节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type node_id: str
        :param hypernode_id: **参数解释**: 超节点唯一标识UUID。 **约束限制**: A5 Server节点（昇腾节点模式）无超节点归属，该字段返回null。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_id: str
        :param health_status: **参数解释**: 节点健康状态 **取值范围**:  - healthy：健康 - sub_healthy：亚健康 - faulty：故障 - maintaining：运维中 
        :type health_status: str
        """
        
        

        self._node_id = None
        self._hypernode_id = None
        self._health_status = None
        self.discriminator = None

        self.node_id = node_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        self.health_status = health_status

    @property
    def node_id(self):
        r"""Gets the node_id of this NodeHealthView.

        **参数解释**: 节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The node_id of this NodeHealthView.
        :rtype: str
        """
        return self._node_id

    @node_id.setter
    def node_id(self, node_id):
        r"""Sets the node_id of this NodeHealthView.

        **参数解释**: 节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param node_id: The node_id of this NodeHealthView.
        :type node_id: str
        """
        self._node_id = node_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this NodeHealthView.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: A5 Server节点（昇腾节点模式）无超节点归属，该字段返回null。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_id of this NodeHealthView.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this NodeHealthView.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: A5 Server节点（昇腾节点模式）无超节点归属，该字段返回null。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_id: The hypernode_id of this NodeHealthView.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def health_status(self):
        r"""Gets the health_status of this NodeHealthView.

        **参数解释**: 节点健康状态 **取值范围**:  - healthy：健康 - sub_healthy：亚健康 - faulty：故障 - maintaining：运维中 

        :return: The health_status of this NodeHealthView.
        :rtype: str
        """
        return self._health_status

    @health_status.setter
    def health_status(self, health_status):
        r"""Sets the health_status of this NodeHealthView.

        **参数解释**: 节点健康状态 **取值范围**:  - healthy：健康 - sub_healthy：亚健康 - faulty：故障 - maintaining：运维中 

        :param health_status: The health_status of this NodeHealthView.
        :type health_status: str
        """
        self._health_status = health_status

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
        if not isinstance(other, NodeHealthView):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
