# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RouterReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'router_id': 'str',
        'router_region': 'str'
    }

    attribute_map = {
        'router_id': 'router_id',
        'router_region': 'router_region'
    }

    def __init__(self, router_id=None, router_region=None):
        r"""RouterReq

        The model defined in huaweicloud sdk

        :param router_id: **参数解释：** 关联VPC的ID。 获取方式：通过查询虚拟私有云VPC列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type router_id: str
        :param router_region: **参数解释：** 关联VPC所在的region。 获取方式：通过查询区域列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type router_region: str
        """
        
        

        self._router_id = None
        self._router_region = None
        self.discriminator = None

        self.router_id = router_id
        if router_region is not None:
            self.router_region = router_region

    @property
    def router_id(self):
        r"""Gets the router_id of this RouterReq.

        **参数解释：** 关联VPC的ID。 获取方式：通过查询虚拟私有云VPC列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The router_id of this RouterReq.
        :rtype: str
        """
        return self._router_id

    @router_id.setter
    def router_id(self, router_id):
        r"""Sets the router_id of this RouterReq.

        **参数解释：** 关联VPC的ID。 获取方式：通过查询虚拟私有云VPC列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param router_id: The router_id of this RouterReq.
        :type router_id: str
        """
        self._router_id = router_id

    @property
    def router_region(self):
        r"""Gets the router_region of this RouterReq.

        **参数解释：** 关联VPC所在的region。 获取方式：通过查询区域列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The router_region of this RouterReq.
        :rtype: str
        """
        return self._router_region

    @router_region.setter
    def router_region(self, router_region):
        r"""Sets the router_region of this RouterReq.

        **参数解释：** 关联VPC所在的region。 获取方式：通过查询区域列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param router_region: The router_region of this RouterReq.
        :type router_region: str
        """
        self._router_region = router_region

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
        if not isinstance(other, RouterReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
