# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CapacityEvaluation:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'availability_zone_id': 'str',
        'hypernode_type': 'str',
        'node_type': 'str',
        'is_available': 'bool'
    }

    attribute_map = {
        'availability_zone_id': 'availability_zone_id',
        'hypernode_type': 'hypernode_type',
        'node_type': 'node_type',
        'is_available': 'is_available'
    }

    def __init__(self, availability_zone_id=None, hypernode_type=None, node_type=None, is_available=None):
        r"""CapacityEvaluation

        The model defined in huaweicloud sdk

        :param availability_zone_id: **参数解释**: 可用区ID。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type availability_zone_id: str
        :param hypernode_type: **参数解释**: 超节点规格。可从查询超节点类型列表接口获取。传入hypernode_types时返回此字段，与node_type互斥。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type hypernode_type: str
        :param node_type: **参数解释**: 节点规格。传入node_types时返回此字段，与hypernode_type互斥。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type node_type: str
        :param is_available: **参数解释**: 是否可购买。 **取值范围**:  - true：可购买。 - false：已售罄。 
        :type is_available: bool
        """
        
        

        self._availability_zone_id = None
        self._hypernode_type = None
        self._node_type = None
        self._is_available = None
        self.discriminator = None

        if availability_zone_id is not None:
            self.availability_zone_id = availability_zone_id
        if hypernode_type is not None:
            self.hypernode_type = hypernode_type
        if node_type is not None:
            self.node_type = node_type
        if is_available is not None:
            self.is_available = is_available

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this CapacityEvaluation.

        **参数解释**: 可用区ID。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The availability_zone_id of this CapacityEvaluation.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this CapacityEvaluation.

        **参数解释**: 可用区ID。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param availability_zone_id: The availability_zone_id of this CapacityEvaluation.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def hypernode_type(self):
        r"""Gets the hypernode_type of this CapacityEvaluation.

        **参数解释**: 超节点规格。可从查询超节点类型列表接口获取。传入hypernode_types时返回此字段，与node_type互斥。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The hypernode_type of this CapacityEvaluation.
        :rtype: str
        """
        return self._hypernode_type

    @hypernode_type.setter
    def hypernode_type(self, hypernode_type):
        r"""Sets the hypernode_type of this CapacityEvaluation.

        **参数解释**: 超节点规格。可从查询超节点类型列表接口获取。传入hypernode_types时返回此字段，与node_type互斥。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param hypernode_type: The hypernode_type of this CapacityEvaluation.
        :type hypernode_type: str
        """
        self._hypernode_type = hypernode_type

    @property
    def node_type(self):
        r"""Gets the node_type of this CapacityEvaluation.

        **参数解释**: 节点规格。传入node_types时返回此字段，与hypernode_type互斥。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The node_type of this CapacityEvaluation.
        :rtype: str
        """
        return self._node_type

    @node_type.setter
    def node_type(self, node_type):
        r"""Sets the node_type of this CapacityEvaluation.

        **参数解释**: 节点规格。传入node_types时返回此字段，与hypernode_type互斥。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param node_type: The node_type of this CapacityEvaluation.
        :type node_type: str
        """
        self._node_type = node_type

    @property
    def is_available(self):
        r"""Gets the is_available of this CapacityEvaluation.

        **参数解释**: 是否可购买。 **取值范围**:  - true：可购买。 - false：已售罄。 

        :return: The is_available of this CapacityEvaluation.
        :rtype: bool
        """
        return self._is_available

    @is_available.setter
    def is_available(self, is_available):
        r"""Sets the is_available of this CapacityEvaluation.

        **参数解释**: 是否可购买。 **取值范围**:  - true：可购买。 - false：已售罄。 

        :param is_available: The is_available of this CapacityEvaluation.
        :type is_available: bool
        """
        self._is_available = is_available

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
        if not isinstance(other, CapacityEvaluation):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
