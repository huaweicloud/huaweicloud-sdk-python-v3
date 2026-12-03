# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreSpaceResourceInstanceForTMS:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'resource_id': 'str',
        'resource_name': 'str',
        'tags': 'list[CoreSpaceTagForTMS]',
        'resource_detail': 'str'
    }

    attribute_map = {
        'resource_id': 'resource_id',
        'resource_name': 'resource_name',
        'tags': 'tags',
        'resource_detail': 'resource_detail'
    }

    def __init__(self, resource_id=None, resource_name=None, tags=None, resource_detail=None):
        r"""CoreSpaceResourceInstanceForTMS

        The model defined in huaweicloud sdk

        :param resource_id: **参数解释：** 资源实例ID。 **取值范围：** 长度1-64字符。 
        :type resource_id: str
        :param resource_name: **参数解释：** 资源实例名称。 **取值范围：** 长度1-128字符。 
        :type resource_name: str
        :param tags: **参数解释：** 资源实例绑定的标签键值对列表，最多包含20个标签。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagForTMS`]
        :param resource_detail: **参数解释：** 资源详细信息。 **取值范围：** 长度0-255字符。 
        :type resource_detail: str
        """
        
        

        self._resource_id = None
        self._resource_name = None
        self._tags = None
        self._resource_detail = None
        self.discriminator = None

        if resource_id is not None:
            self.resource_id = resource_id
        if resource_name is not None:
            self.resource_name = resource_name
        if tags is not None:
            self.tags = tags
        if resource_detail is not None:
            self.resource_detail = resource_detail

    @property
    def resource_id(self):
        r"""Gets the resource_id of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源实例ID。 **取值范围：** 长度1-64字符。 

        :return: The resource_id of this CoreSpaceResourceInstanceForTMS.
        :rtype: str
        """
        return self._resource_id

    @resource_id.setter
    def resource_id(self, resource_id):
        r"""Sets the resource_id of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源实例ID。 **取值范围：** 长度1-64字符。 

        :param resource_id: The resource_id of this CoreSpaceResourceInstanceForTMS.
        :type resource_id: str
        """
        self._resource_id = resource_id

    @property
    def resource_name(self):
        r"""Gets the resource_name of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源实例名称。 **取值范围：** 长度1-128字符。 

        :return: The resource_name of this CoreSpaceResourceInstanceForTMS.
        :rtype: str
        """
        return self._resource_name

    @resource_name.setter
    def resource_name(self, resource_name):
        r"""Sets the resource_name of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源实例名称。 **取值范围：** 长度1-128字符。 

        :param resource_name: The resource_name of this CoreSpaceResourceInstanceForTMS.
        :type resource_name: str
        """
        self._resource_name = resource_name

    @property
    def tags(self):
        r"""Gets the tags of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源实例绑定的标签键值对列表，最多包含20个标签。 

        :return: The tags of this CoreSpaceResourceInstanceForTMS.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagForTMS`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源实例绑定的标签键值对列表，最多包含20个标签。 

        :param tags: The tags of this CoreSpaceResourceInstanceForTMS.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTagForTMS`]
        """
        self._tags = tags

    @property
    def resource_detail(self):
        r"""Gets the resource_detail of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源详细信息。 **取值范围：** 长度0-255字符。 

        :return: The resource_detail of this CoreSpaceResourceInstanceForTMS.
        :rtype: str
        """
        return self._resource_detail

    @resource_detail.setter
    def resource_detail(self, resource_detail):
        r"""Sets the resource_detail of this CoreSpaceResourceInstanceForTMS.

        **参数解释：** 资源详细信息。 **取值范围：** 长度0-255字符。 

        :param resource_detail: The resource_detail of this CoreSpaceResourceInstanceForTMS.
        :type resource_detail: str
        """
        self._resource_detail = resource_detail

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
        if not isinstance(other, CoreSpaceResourceInstanceForTMS):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
