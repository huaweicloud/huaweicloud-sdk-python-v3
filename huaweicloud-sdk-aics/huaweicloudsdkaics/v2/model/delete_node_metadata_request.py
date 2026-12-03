# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DeleteNodeMetadataRequest:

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
        'key': 'str'
    }

    attribute_map = {
        'node_id': 'node_id',
        'key': 'key'
    }

    def __init__(self, node_id=None, key=None):
        r"""DeleteNodeMetadataRequest

        The model defined in huaweicloud sdk

        :param node_id: **参数解释** : 节点ID。 **约束限制** : 不涉及。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 
        :type node_id: str
        :param key: **参数解释** : 元数据键。 **约束限制** : 不允许传入以_sys_开头的key或系统保留key值。 **取值范围** : 长度1-200，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;、\&quot;:\&quot;组成。 **默认取值** : 不涉及。 
        :type key: str
        """
        
        

        self._node_id = None
        self._key = None
        self.discriminator = None

        self.node_id = node_id
        self.key = key

    @property
    def node_id(self):
        r"""Gets the node_id of this DeleteNodeMetadataRequest.

        **参数解释** : 节点ID。 **约束限制** : 不涉及。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :return: The node_id of this DeleteNodeMetadataRequest.
        :rtype: str
        """
        return self._node_id

    @node_id.setter
    def node_id(self, node_id):
        r"""Sets the node_id of this DeleteNodeMetadataRequest.

        **参数解释** : 节点ID。 **约束限制** : 不涉及。 **取值范围** : UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值** : 不涉及。 

        :param node_id: The node_id of this DeleteNodeMetadataRequest.
        :type node_id: str
        """
        self._node_id = node_id

    @property
    def key(self):
        r"""Gets the key of this DeleteNodeMetadataRequest.

        **参数解释** : 元数据键。 **约束限制** : 不允许传入以_sys_开头的key或系统保留key值。 **取值范围** : 长度1-200，只能由英文字母、数字及\"_\"、\"-\"、\".\"、\":\"组成。 **默认取值** : 不涉及。 

        :return: The key of this DeleteNodeMetadataRequest.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this DeleteNodeMetadataRequest.

        **参数解释** : 元数据键。 **约束限制** : 不允许传入以_sys_开头的key或系统保留key值。 **取值范围** : 长度1-200，只能由英文字母、数字及\"_\"、\"-\"、\".\"、\":\"组成。 **默认取值** : 不涉及。 

        :param key: The key of this DeleteNodeMetadataRequest.
        :type key: str
        """
        self._key = key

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
        if not isinstance(other, DeleteNodeMetadataRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
