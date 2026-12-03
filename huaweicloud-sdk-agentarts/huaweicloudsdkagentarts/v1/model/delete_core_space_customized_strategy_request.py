# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DeleteCoreSpaceCustomizedStrategyRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'space_id': 'str',
        'strategy_id': 'str'
    }

    attribute_map = {
        'space_id': 'space_id',
        'strategy_id': 'strategy_id'
    }

    def __init__(self, space_id=None, strategy_id=None):
        r"""DeleteCoreSpaceCustomizedStrategyRequest

        The model defined in huaweicloud sdk

        :param space_id: **参数解释：** Space ID是记忆空间的唯一标识，可通过\&quot;创建Space\&quot;获取。 **约束限制：** 不涉及。 **取值范围：** UUID格式。示例：123e4567-e89b-12d3-a456-426614174001。 **默认取值：** 不涉及。 
        :type space_id: str
        :param strategy_id: **参数解释：** 策略 ID，唯一标识一个记忆策略，可通过“创建自定义策略”或“列出策略”接口获取。 **约束限制：** 仅支持字母、数字和中划线。 **取值范围：** 长度1-48字符。 **默认取值：** 不涉及。 
        :type strategy_id: str
        """
        
        

        self._space_id = None
        self._strategy_id = None
        self.discriminator = None

        self.space_id = space_id
        self.strategy_id = strategy_id

    @property
    def space_id(self):
        r"""Gets the space_id of this DeleteCoreSpaceCustomizedStrategyRequest.

        **参数解释：** Space ID是记忆空间的唯一标识，可通过\"创建Space\"获取。 **约束限制：** 不涉及。 **取值范围：** UUID格式。示例：123e4567-e89b-12d3-a456-426614174001。 **默认取值：** 不涉及。 

        :return: The space_id of this DeleteCoreSpaceCustomizedStrategyRequest.
        :rtype: str
        """
        return self._space_id

    @space_id.setter
    def space_id(self, space_id):
        r"""Sets the space_id of this DeleteCoreSpaceCustomizedStrategyRequest.

        **参数解释：** Space ID是记忆空间的唯一标识，可通过\"创建Space\"获取。 **约束限制：** 不涉及。 **取值范围：** UUID格式。示例：123e4567-e89b-12d3-a456-426614174001。 **默认取值：** 不涉及。 

        :param space_id: The space_id of this DeleteCoreSpaceCustomizedStrategyRequest.
        :type space_id: str
        """
        self._space_id = space_id

    @property
    def strategy_id(self):
        r"""Gets the strategy_id of this DeleteCoreSpaceCustomizedStrategyRequest.

        **参数解释：** 策略 ID，唯一标识一个记忆策略，可通过“创建自定义策略”或“列出策略”接口获取。 **约束限制：** 仅支持字母、数字和中划线。 **取值范围：** 长度1-48字符。 **默认取值：** 不涉及。 

        :return: The strategy_id of this DeleteCoreSpaceCustomizedStrategyRequest.
        :rtype: str
        """
        return self._strategy_id

    @strategy_id.setter
    def strategy_id(self, strategy_id):
        r"""Sets the strategy_id of this DeleteCoreSpaceCustomizedStrategyRequest.

        **参数解释：** 策略 ID，唯一标识一个记忆策略，可通过“创建自定义策略”或“列出策略”接口获取。 **约束限制：** 仅支持字母、数字和中划线。 **取值范围：** 长度1-48字符。 **默认取值：** 不涉及。 

        :param strategy_id: The strategy_id of this DeleteCoreSpaceCustomizedStrategyRequest.
        :type strategy_id: str
        """
        self._strategy_id = strategy_id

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
        if not isinstance(other, DeleteCoreSpaceCustomizedStrategyRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
