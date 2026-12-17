# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListDashboardWidgetsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'dashboard_id': 'str',
        'group_id': 'str'
    }

    attribute_map = {
        'dashboard_id': 'dashboard_id',
        'group_id': 'group_id'
    }

    def __init__(self, dashboard_id=None, group_id=None):
        r"""ListDashboardWidgetsRequest

        The model defined in huaweicloud sdk

        :param dashboard_id: **参数解释**： 监控看板ID，通过[[查询监控看板列表](https://support.huaweicloud.com/api-ces/ListDashboardInfos.html)](tag:hc)[[查询监控看板列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ListDashboardInfos.html)](tag:hk)[[查询监控看板列表](https://support.huaweicloud.com/eu/api-ces/ListDashboardInfos.html)](tag:hws_eu)[[查询监控看板列表](ListDashboardInfos.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)接口获取监控看板ID。 **约束限制**： 不涉及。 **取值范围**： 以db开头，包含22个字母和数字，长度为24个字符。 **默认取值**： 不涉及。 
        :type dashboard_id: str
        :param group_id: **参数解释**： 视图所在的分组id **约束限制**： 不涉及。 **取值范围**： 字符串必须以dg开头，后跟22个字母和数字，总长度为24个字符或者为default，default代表不分组 **默认取值**： 不涉及。 
        :type group_id: str
        """
        
        

        self._dashboard_id = None
        self._group_id = None
        self.discriminator = None

        self.dashboard_id = dashboard_id
        if group_id is not None:
            self.group_id = group_id

    @property
    def dashboard_id(self):
        r"""Gets the dashboard_id of this ListDashboardWidgetsRequest.

        **参数解释**： 监控看板ID，通过[[查询监控看板列表](https://support.huaweicloud.com/api-ces/ListDashboardInfos.html)](tag:hc)[[查询监控看板列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ListDashboardInfos.html)](tag:hk)[[查询监控看板列表](https://support.huaweicloud.com/eu/api-ces/ListDashboardInfos.html)](tag:hws_eu)[[查询监控看板列表](ListDashboardInfos.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)接口获取监控看板ID。 **约束限制**： 不涉及。 **取值范围**： 以db开头，包含22个字母和数字，长度为24个字符。 **默认取值**： 不涉及。 

        :return: The dashboard_id of this ListDashboardWidgetsRequest.
        :rtype: str
        """
        return self._dashboard_id

    @dashboard_id.setter
    def dashboard_id(self, dashboard_id):
        r"""Sets the dashboard_id of this ListDashboardWidgetsRequest.

        **参数解释**： 监控看板ID，通过[[查询监控看板列表](https://support.huaweicloud.com/api-ces/ListDashboardInfos.html)](tag:hc)[[查询监控看板列表](https://support.huaweicloud.com/intl/zh-cn/api-ces/ListDashboardInfos.html)](tag:hk)[[查询监控看板列表](https://support.huaweicloud.com/eu/api-ces/ListDashboardInfos.html)](tag:hws_eu)[[查询监控看板列表](ListDashboardInfos.xml)](tag:ax,cmcc,ctc,dt,dt_test,hcso_dt,fcs,fcs_vm,mix,g42,hk_g42,hk_sbc,hk_tm,hk_vdf,hws_ocb,ocb,sbc,srg)接口获取监控看板ID。 **约束限制**： 不涉及。 **取值范围**： 以db开头，包含22个字母和数字，长度为24个字符。 **默认取值**： 不涉及。 

        :param dashboard_id: The dashboard_id of this ListDashboardWidgetsRequest.
        :type dashboard_id: str
        """
        self._dashboard_id = dashboard_id

    @property
    def group_id(self):
        r"""Gets the group_id of this ListDashboardWidgetsRequest.

        **参数解释**： 视图所在的分组id **约束限制**： 不涉及。 **取值范围**： 字符串必须以dg开头，后跟22个字母和数字，总长度为24个字符或者为default，default代表不分组 **默认取值**： 不涉及。 

        :return: The group_id of this ListDashboardWidgetsRequest.
        :rtype: str
        """
        return self._group_id

    @group_id.setter
    def group_id(self, group_id):
        r"""Sets the group_id of this ListDashboardWidgetsRequest.

        **参数解释**： 视图所在的分组id **约束限制**： 不涉及。 **取值范围**： 字符串必须以dg开头，后跟22个字母和数字，总长度为24个字符或者为default，default代表不分组 **默认取值**： 不涉及。 

        :param group_id: The group_id of this ListDashboardWidgetsRequest.
        :type group_id: str
        """
        self._group_id = group_id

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
        if not isinstance(other, ListDashboardWidgetsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
